#!/usr/bin/env python3
"""
Final local validation helper for the slimmed NocturneBlockus / Blockus 1.20.1 project.

Run from the repository root:
    py .\final_validate_blockus.py

Optional:
    py .\final_validate_blockus.py --jar .\build\libs\blockus-2.18+1.20.1.jar
    py .\final_validate_blockus.py --expect-no-amethyst
    py .\final_validate_blockus.py --run-audit

It writes:
    final_validation_reports/final_validation_summary.txt
    final_validation_reports/final_validation_details.json
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import subprocess
import sys
import zipfile
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Iterable


@dataclass
class Check:
    name: str
    status: str  # PASS, WARN, FAIL, INFO
    detail: str


def p(rel: str) -> Path:
    return Path.cwd() / rel


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return path.read_text(encoding="utf-8-sig")
    except FileNotFoundError:
        return ""


def load_json(path: Path):
    try:
        return json.loads(read_text(path))
    except Exception:
        return None


def result_exists(rel: str) -> bool:
    return p(rel).exists()


def add(checks: list[Check], name: str, status: str, detail: str):
    checks.append(Check(name, status, detail))


def jar_entries(jar_path: Path) -> set[str]:
    if not jar_path.exists():
        return set()
    with zipfile.ZipFile(jar_path, "r") as zf:
        return set(zf.namelist())


def find_default_jar() -> Path | None:
    libs = p("build/libs")
    if not libs.exists():
        return None
    jars = sorted(
        [x for x in libs.glob("*.jar") if not re.search(r"(sources|dev|javadoc)", x.name, re.I)],
        key=lambda x: x.stat().st_mtime,
        reverse=True,
    )
    return jars[0] if jars else None


def run_cmd(cmd: list[str]) -> tuple[int, str]:
    try:
        cp = subprocess.run(cmd, cwd=Path.cwd(), text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        return cp.returncode, cp.stdout
    except FileNotFoundError as e:
        return 127, str(e)


def csv_row_count(path: Path) -> int | None:
    if not path.exists():
        return None
    try:
        with path.open("r", encoding="utf-8-sig", newline="") as f:
            return max(0, sum(1 for _ in csv.DictReader(f)))
    except Exception:
        return None


def find_files_matching(root: Path, pattern: str) -> list[Path]:
    if not root.exists():
        return []
    return [x for x in root.rglob(pattern) if x.is_file()]


def recipe_result(path: Path) -> str | None:
    data = load_json(path)
    if not isinstance(data, dict):
        return None
    result = data.get("result")
    if isinstance(result, str):
        return result
    if isinstance(result, dict):
        return result.get("item")
    return None


def recipe_ingredient_ids(data) -> set[str]:
    found: set[str] = set()

    def walk(x):
        if isinstance(x, dict):
            if "item" in x and isinstance(x["item"], str):
                found.add(x["item"])
            if "tag" in x and isinstance(x["tag"], str):
                found.add("#" + x["tag"])
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)

    walk(data)
    return found


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jar", type=str, default=None, help="Path to built jar to inspect.")
    ap.add_argument("--expect-no-amethyst", action="store_true", help="Treat any blockus amethyst resource/recipe/registration as a failure.")
    ap.add_argument("--run-audit", action="store_true", help="Run audit_blockus_bundle_aware_v2.py if present.")
    args = ap.parse_args()

    checks: list[Check] = []
    outdir = p("final_validation_reports")
    outdir.mkdir(exist_ok=True)

    # Core project layout.
    add(checks, "Project root build.gradle", "PASS" if result_exists("build.gradle") else "FAIL", "Found build.gradle." if result_exists("build.gradle") else "Missing build.gradle.")
    add(checks, "fabric.mod.json", "PASS" if result_exists("src/main/resources/fabric.mod.json") else "FAIL", "Found Fabric metadata." if result_exists("src/main/resources/fabric.mod.json") else "Missing Fabric metadata.")

    # Resource source inclusion.
    build_gradle = read_text(p("build.gradle"))
    if "src/main/generated" in build_gradle:
        add(checks, "Generated resources included", "PASS", "build.gradle includes src/main/generated as a resources srcDir.")
    else:
        add(checks, "Generated resources included", "WARN", "build.gradle does not visibly include src/main/generated. Generated recipes/assets may not pack.")

    # Mining tags.
    plural_pickaxe = p("src/main/resources/data/minecraft/tags/blocks/mineable/pickaxe.json")
    generated_plural_pickaxe = p("src/main/generated/data/minecraft/tags/blocks/mineable/pickaxe.json")
    singular_pickaxe = p("src/main/generated/data/minecraft/tags/block/mineable/pickaxe.json")
    if plural_pickaxe.exists() or generated_plural_pickaxe.exists():
        add(checks, "Pickaxe tag source", "PASS", f"Found plural pickaxe tag at {'resources' if plural_pickaxe.exists() else 'generated'} path.")
    else:
        add(checks, "Pickaxe tag source", "FAIL", "No plural minecraft/tags/blocks/mineable/pickaxe.json found in resources or generated.")
    if singular_pickaxe.exists():
        add(checks, "Stale singular mining tag path", "WARN", "src/main/generated/data/minecraft/tags/block/mineable/pickaxe.json still exists. Prefer removing singular tags/block paths for 1.20.1.")
    else:
        add(checks, "Stale singular mining tag path", "PASS", "No singular generated pickaxe tag found.")

    # Key recipe files expected after latest repairs.
    expected_recipes = {
        "Viridite base": "src/main/generated/data/blockus/recipes/viridite.json",
        "Phantom Purpur Block base": "src/main/generated/data/blockus/recipes/phantom_purpur_block.json",
        "Mossy Tuff Brick Slab stonecutting": "src/main/generated/data/blockus/recipes/mossy_tuff_brick_slab_from_mossy_tuff_bricks_stonecutting.json",
        "Mossy Tuff Brick Stairs stonecutting": "src/main/generated/data/blockus/recipes/mossy_tuff_brick_stairs_from_mossy_tuff_bricks_stonecutting.json",
        "Tuff Tiles from Tuff": "src/main/generated/data/blockus/recipes/tuff_tiles_from_tuff_stonecutting.json",
        "Cobbled Deepslate Bricks from Cobbled Deepslate": "src/main/generated/data/blockus/recipes/cobbled_deepslate_bricks_from_cobbled_deepslate_stonecutting.json",
        "Obsidian Bricks from Obsidian": "src/main/generated/data/blockus/recipes/obsidian_bricks_from_obsidian_stonecutting.json",
        "Ice Bricks from Ice": "src/main/generated/data/blockus/recipes/ice_bricks_from_ice_stonecutting.json",
    }
    for label, rel in expected_recipes.items():
        add(checks, f"Recipe present: {label}", "PASS" if result_exists(rel) else "FAIL", rel if result_exists(rel) else f"Missing {rel}")

    # Phantom purpur derivative sanity: no derivatives should use vanilla purpur block/bricks as direct ingredient if project wants phantom base.
    recipes_root = p("src/main/generated/data/blockus/recipes")
    phantom_bad = []
    if recipes_root.exists():
        for f in recipes_root.glob("*phantom_purpur*.json"):
            data = load_json(f)
            if not isinstance(data, dict):
                continue
            result = recipe_result(f) or ""
            if result == "blockus:phantom_purpur_block":
                continue
            ingredients = recipe_ingredient_ids(data)
            if "minecraft:purpur_block" in ingredients or "minecraft:purpur_pillar" in ingredients or "blockus:purpur_bricks" in ingredients:
                phantom_bad.append(str(f.relative_to(Path.cwd())))
    add(checks, "Phantom Purpur derivative inputs", "PASS" if not phantom_bad else "WARN",
        "All checked phantom purpur derivative recipes appear to derive from phantom purpur sources."
        if not phantom_bad else "These phantom purpur recipes may still derive from purpur instead of phantom_purpur_block: " + ", ".join(phantom_bad[:20]))

    # Amethyst removal check.
    blockus_blocks = read_text(p("src/main/java/com/brand/blockus/registry/content/BlockusBlocks.java"))
    amethyst_sources = []
    for root in [p("src/main/java"), p("src/main/resources"), p("src/main/generated")]:
        if root.exists():
            for f in root.rglob("*amethyst*"):
                if f.is_file():
                    amethyst_sources.append(str(f.relative_to(Path.cwd())))
    if args.expect_no_amethyst:
        if "AMETHYST" in blockus_blocks or "amethyst" in blockus_blocks or amethyst_sources:
            add(checks, "Amethyst removed", "FAIL", "Amethyst references/files remain: " + ", ".join(amethyst_sources[:20]))
        else:
            add(checks, "Amethyst removed", "PASS", "No amethyst registration/resource files detected.")
    else:
        if amethyst_sources or "amethyst" in blockus_blocks:
            add(checks, "Amethyst state", "INFO", "Amethyst references/resources exist. Use --expect-no-amethyst if they should be gone.")
        else:
            add(checks, "Amethyst state", "PASS", "No amethyst references/resources detected.")

    # Audit results if present.
    audit_files = [
        ("v2 missing loot tables", "audit_reports/v2_missing_loot_tables.csv"),
        ("v2 stale recipe outputs", "audit_reports/v2_stale_recipe_outputs.csv"),
        ("v2 invalid recipe references", "audit_reports/v2_invalid_recipe_references.csv"),
        ("v2 invalid tool tag references", "audit_reports/v2_invalid_tool_tag_references.csv"),
        ("bundle-aware missing loot tables", "audit_reports/bundle_aware_missing_loot_tables.csv"),
        ("bundle-aware stale recipe outputs", "audit_reports/bundle_aware_stale_recipe_outputs.csv"),
        ("bundle-aware invalid recipe references", "audit_reports/bundle_aware_invalid_recipe_references.csv"),
        ("bundle-aware invalid tool tag references", "audit_reports/bundle_aware_invalid_tool_tag_references.csv"),
    ]
    for label, rel in audit_files:
        count = csv_row_count(p(rel))
        if count is None:
            continue
        status = "PASS" if count == 0 else ("WARN" if "without_recipe" in label else "FAIL")
        add(checks, f"Audit report: {label}", status, f"{rel}: {count} rows")

    if args.run_audit:
        audit_script = p("audit_blockus_bundle_aware_v2.py")
        if audit_script.exists():
            code, out = run_cmd([sys.executable, str(audit_script)])
            (outdir / "audit_blockus_bundle_aware_v2_output.txt").write_text(out, encoding="utf-8")
            add(checks, "Run audit_blockus_bundle_aware_v2.py", "PASS" if code == 0 else "FAIL", f"Exit code {code}. Output saved.")
        else:
            add(checks, "Run audit_blockus_bundle_aware_v2.py", "WARN", "Script not found.")

    # JAR inspection.
    jar = Path(args.jar) if args.jar else find_default_jar()
    if jar and jar.exists():
        entries = jar_entries(jar)
        add(checks, "Built JAR found", "PASS", str(jar))
        add(checks, "JAR pickaxe tag plural path", "PASS" if "data/minecraft/tags/blocks/mineable/pickaxe.json" in entries else "FAIL",
            "data/minecraft/tags/blocks/mineable/pickaxe.json is present." if "data/minecraft/tags/blocks/mineable/pickaxe.json" in entries else "Plural pickaxe tag missing from JAR.")
        add(checks, "JAR stale singular pickaxe tag", "PASS" if "data/minecraft/tags/block/mineable/pickaxe.json" not in entries else "WARN",
            "No singular pickaxe tag in JAR." if "data/minecraft/tags/block/mineable/pickaxe.json" not in entries else "JAR still includes data/minecraft/tags/block/mineable/pickaxe.json.")
        for label, rel in expected_recipes.items():
            jar_rel = rel.replace("src/main/generated/", "").replace("src/main/resources/", "")
            add(checks, f"JAR recipe: {label}", "PASS" if jar_rel in entries else "FAIL", jar_rel if jar_rel in entries else f"Missing from JAR: {jar_rel}")
        if args.expect_no_amethyst:
            amethyst_entries = [e for e in entries if "amethyst" in e.lower()]
            add(checks, "JAR amethyst removed", "PASS" if not amethyst_entries else "FAIL",
                "No amethyst entries in JAR." if not amethyst_entries else "Amethyst entries remain in JAR: " + ", ".join(amethyst_entries[:30]))
    else:
        add(checks, "Built JAR found", "WARN", "No built JAR found. Run .\\gradlew.bat clean build first, or pass --jar.")

    # Git cleanliness.
    code, out = run_cmd(["git", "status", "--short"])
    if code == 0:
        if out.strip():
            add(checks, "Git working tree", "WARN", "Uncommitted changes exist:\n" + out[:4000])
        else:
            add(checks, "Git working tree", "PASS", "Working tree clean.")
    else:
        add(checks, "Git working tree", "INFO", "Could not run git status.")

    details = {"checks": [asdict(c) for c in checks]}
    (outdir / "final_validation_details.json").write_text(json.dumps(details, indent=2), encoding="utf-8")

    fail_count = sum(1 for c in checks if c.status == "FAIL")
    warn_count = sum(1 for c in checks if c.status == "WARN")

    lines = []
    lines.append("Blockus final validation summary")
    lines.append("=" * 34)
    lines.append(f"FAIL: {fail_count}")
    lines.append(f"WARN: {warn_count}")
    lines.append("")
    for c in checks:
        lines.append(f"[{c.status}] {c.name}")
        lines.append(f"  {c.detail}")
    summary = "\n".join(lines) + "\n"
    (outdir / "final_validation_summary.txt").write_text(summary, encoding="utf-8")
    print(summary)

    if fail_count:
        sys.exit(2)
    if warn_count:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
