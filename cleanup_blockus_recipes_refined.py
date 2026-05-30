#!/usr/bin/env python3
"""
Refined Blockus recipe cleanup based on audit_reports/*.csv.

Default behavior is plan-only. It writes:
  audit_reports/refined_recipe_cleanup_plan.csv
  audit_reports/refined_safe_delete_recipe_list.txt
  audit_reports/manual_recipe_repairs.csv

Safe mode deletes:
  1. recipes whose blockus output is not registered
  2. recipes that output vanilla items but reference removed Blockus ingredients
  3. broken duplicate recipes where the same live output has at least one clean recipe left

It does NOT delete live-output recipes when every recipe for that included block is broken.
Those go into manual_recipe_repairs.csv instead.
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path
from typing import Dict, List, Set


ROOT = Path.cwd()
AUDIT = ROOT / "audit_reports"


def read_csv(path: Path) -> list[dict]:
    if not path.exists():
        raise SystemExit(f"Missing required report: {path}")
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def split_ids(value: str | None) -> list[str]:
    if not value:
        return []
    return [x for x in value.split(";") if x]


def write_csv(path: Path, rows: list[dict], fieldnames: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)


def write_lines(path: Path, lines: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")


def recipe_path(report_path: str) -> Path:
    return ROOT / report_path.replace("/", "\\" if "\\" in str(ROOT) else "/")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply-safe", action="store_true", help="Delete safe recipe files only.")
    parser.add_argument("--apply-strict", action="store_true", help="Also delete live-output broken recipes. Not recommended until reviewed.")
    args = parser.parse_args()

    recipe_index = read_csv(AUDIT / "recipe_index.csv")
    stale_rows = read_csv(AUDIT / "stale_recipe_outputs.csv")
    invalid_rows = read_csv(AUDIT / "invalid_recipe_references.csv")

    stale_recipes: Set[str] = {r["recipe"] for r in stale_rows}
    invalid_recipes: Set[str] = {r["recipe"] for r in invalid_rows}

    invalid_ids_by_recipe: Dict[str, Set[str]] = {}
    for row in invalid_rows:
        invalid_ids_by_recipe.setdefault(row["recipe"], set()).add(row["id"])

    by_recipe: Dict[str, dict] = {r["recipe"]: r for r in recipe_index}

    # Live Blockus outputs are outputs from recipes that the audit did not call stale.
    live_blockus_outputs: Set[str] = set()
    for row in recipe_index:
        if row["recipe"] in stale_recipes:
            continue
        for out in split_ids(row.get("outputs")):
            if out.startswith("blockus:"):
                live_blockus_outputs.add(out)

    # Compute clean recipe count per live output if all stale/invalid recipes are ignored.
    clean_count_by_output: Dict[str, int] = {out: 0 for out in live_blockus_outputs}
    for row in recipe_index:
        recipe = row["recipe"]
        if recipe in stale_recipes or recipe in invalid_recipes:
            continue
        for out in split_ids(row.get("outputs")):
            if out in clean_count_by_output:
                clean_count_by_output[out] += 1

    plan: list[dict] = []

    for recipe, row in by_recipe.items():
        outputs = split_ids(row.get("outputs"))
        blockus_outputs = [x for x in outputs if x.startswith("blockus:")]
        invalid_refs = sorted(invalid_ids_by_recipe.get(recipe, []))

        if recipe in stale_recipes:
            action = "delete"
            category = "delete_stale_output"
            reason = "recipe output is a blockus ID that audit says is not registered"
        elif recipe in invalid_recipes:
            if not blockus_outputs:
                action = "delete"
                category = "delete_invalid_vanilla_output"
                reason = "recipe outputs vanilla/non-blockus item and references removed Blockus ingredient"
            elif all(clean_count_by_output.get(out, 0) > 0 for out in blockus_outputs):
                action = "delete"
                category = "delete_invalid_has_clean_alternative"
                reason = "recipe is broken, but every live output has another clean recipe"
            else:
                action = "review"
                category = "manual_repair_live_output"
                reason = "recipe outputs included Blockus block, but all known recipes for that output are broken"
        else:
            continue

        plan.append({
            "action": action,
            "category": category,
            "recipe": recipe,
            "outputs": row.get("outputs", ""),
            "inputs": row.get("inputs", ""),
            "invalid_references": ";".join(invalid_refs),
            "reason": reason,
        })

    fieldnames = ["action", "category", "recipe", "outputs", "inputs", "invalid_references", "reason"]
    write_csv(AUDIT / "refined_recipe_cleanup_plan.csv", plan, fieldnames)

    safe_delete = [r for r in plan if r["action"] == "delete"]
    manual = [r for r in plan if r["category"] == "manual_repair_live_output"]
    strict_delete = [r for r in plan if r["category"] in {
        "delete_stale_output",
        "delete_invalid_vanilla_output",
        "delete_invalid_has_clean_alternative",
        "manual_repair_live_output",
    }]

    write_lines(AUDIT / "refined_safe_delete_recipe_list.txt", sorted({r["recipe"] for r in safe_delete}))
    write_lines(AUDIT / "refined_strict_delete_recipe_list.txt", sorted({r["recipe"] for r in strict_delete}))
    write_csv(AUDIT / "manual_recipe_repairs.csv", manual, fieldnames)

    print("Refined recipe cleanup plan written.")
    print(f"Plan rows: {len(plan)}")
    for category in sorted({r["category"] for r in plan}):
        n = len({r["recipe"] for r in plan if r["category"] == category})
        print(f"{category}: {n} recipe files")
    print(f"Safe deletions: {len({r['recipe'] for r in safe_delete})} recipe files")
    print(f"Manual repair recipes left untouched: {len({r['recipe'] for r in manual})} recipe files")

    if args.apply_safe or args.apply_strict:
        targets = strict_delete if args.apply_strict else safe_delete
        deleted = 0
        missing = 0
        for row in targets:
            path = recipe_path(row["recipe"])
            if path.exists():
                path.unlink()
                deleted += 1
            else:
                missing += 1
        print(f"Deleted recipe files: {deleted}")
        if missing:
            print(f"Recipe files already missing/skipped: {missing}")

    if args.apply_strict:
        print("Strict mode also deleted manual-repair live-output recipes.")
        print("Rerun audit_blockus.py and review registered_blocks_without_recipe_outputs.csv.")
    elif args.apply_safe:
        print("Safe cleanup complete. Rerun: py .\\audit_blockus.py")
        print("Then inspect: audit_reports\\manual_recipe_repairs.csv")


if __name__ == "__main__":
    main()
