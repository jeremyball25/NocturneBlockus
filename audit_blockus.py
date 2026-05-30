#!/usr/bin/env python3
"""
Blockus slim-down audit helper.
Run from the repository root:
    python audit_blockus.py
It writes CSV reports into ./audit_reports/.
No files are modified.
"""
from __future__ import annotations

import csv
import json
import re
from pathlib import Path
from typing import Any, Iterable

ROOT = Path.cwd()
OUT = ROOT / "audit_reports"
MODID = "blockus"

COLORS = [
    "white", "orange", "magenta", "light_blue", "yellow", "lime", "pink", "gray",
    "light_gray", "cyan", "purple", "blue", "brown", "green", "red", "black",
]

# Vanilla IDs that are known not to exist in Minecraft 1.20.1 but often leak in from newer Blockus data.
KNOWN_NOT_1_20_1 = {
    "minecraft:tuff_bricks",
    "minecraft:tuff_brick_slab",
    "minecraft:tuff_brick_stairs",
    "minecraft:tuff_brick_wall",
    "minecraft:polished_tuff",
    "minecraft:polished_tuff_slab",
    "minecraft:polished_tuff_stairs",
    "minecraft:polished_tuff_wall",
    "minecraft:chiseled_tuff",
    "minecraft:copper_torch",
}

# Things you explicitly do not want forced into mining tags.
TOOL_TAG_EXEMPT_SUBSTRINGS = (
    "lamp", "lantern", "paper", "button", "flower_pot",
)

STONEISH_SUBSTRINGS = (
    "tuff", "deepslate", "sculk", "amethyst", "obsidian", "ice", "magma", "blaze",
    "netherrack", "bluestone", "viridite", "purpur", "stonecutter", "stars_block",
    "nether_stars_block", "cube", "pressure_plate", "snow", "pillar", "bricks", "tiles",
    "paving", "polished", "chiseled", "reinforced",
)


def strip_bom_text(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig", errors="replace")


def load_json(path: Path) -> Any | None:
    try:
        return json.loads(strip_bom_text(path))
    except Exception as exc:
        return {"__parse_error__": str(exc)}


def write_csv(name: str, rows: list[dict[str, Any]], fields: list[str]) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / name).open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for row in rows:
            writer.writerow({k: row.get(k, "") for k in fields})


def singular_family(base: str) -> str:
    if base.endswith("_block"):
        return base[:-6]
    if base.endswith("bricks"):
        return base[:-1]  # bricks -> brick
    if base.endswith("tiles"):
        return base[:-1]  # tiles -> tile
    return base


def var_to_id(name: str) -> str:
    return name.lower()


def parse_registered_blocks() -> set[str]:
    java = ROOT / "src/main/java/com/brand/blockus/registry/content/BlockusBlocks.java"
    if not java.exists():
        raise FileNotFoundError(f"Cannot find {java}")
    src = strip_bom_text(java)
    blocks: set[str] = set()

    # Direct string-first block factory/helper registrations.
    direct_funcs = [
        "registerCopy", "registerOf", "registerNetherStarBlock", "stoneDoor", "stoneTrapdoor",
        "woodenPane", "woodenDoor", "woodenTrapdoor", "lampBlock", "litRedstoneLamp",
        "redstoneLamp", "pillar2",
    ]
    direct_re = re.compile(r"(?:" + "|".join(map(re.escape, direct_funcs)) + r")\s*\(\s*\"([a-z0-9_]+)\"")
    blocks.update(direct_re.findall(src))

    # BSSW families.
    bssw_re = re.compile(r"BSSWBundle\s*\.\s*of\s*\(\s*\"([a-z0-9_]+)\"(?P<body>.*?)(?=public\s+static\s+final|\}\s*$)")
    for m in bssw_re.finditer(src):
        base = m.group(1)
        body = m.group("body")
        fam = singular_family(base)
        include_wall = ".includeWall(false)" not in body
        blocks.add(base)
        blocks.add(f"{fam}_slab")
        blocks.add(f"{fam}_stairs")
        if include_wall:
            blocks.add(f"{fam}_wall")

    # Stained lamp families.
    for base in re.findall(r"StainedBlockBundle\s*\.\s*of\s*\(\s*\"([a-z0-9_]+)\"", src):
        for c in COLORS:
            blocks.add(f"{c}_{base}")

    # Helper calls where assignment variable is the ID.
    assigned_helper_re = re.compile(
        r"public\s+static\s+final\s+Block\s+([A-Z0-9_]+)\s*=\s*"
        r"(?:stonePressurePlate|stoneButton|pillar)\s*\("
    )
    for var in assigned_helper_re.findall(src):
        blocks.add(var_to_id(var))

    return blocks


def iter_json_files(*relative_parts: str) -> Iterable[Path]:
    root = ROOT.joinpath(*relative_parts)
    if root.exists():
        yield from root.rglob("*.json")


def loot_table_paths(block_id: str) -> list[Path]:
    rel = f"data/{MODID}/loot_tables/blocks/{block_id}.json"
    return [ROOT / "src/main/resources" / rel, ROOT / "src/main/generated" / rel]


def has_loot_table(block_id: str) -> bool:
    return any(p.exists() for p in loot_table_paths(block_id))


def extract_tag_values(obj: Any) -> set[str]:
    vals: set[str] = set()
    if not isinstance(obj, dict):
        return vals
    for v in obj.get("values", []):
        if isinstance(v, str):
            vals.add(v)
        elif isinstance(v, dict) and isinstance(v.get("id"), str):
            vals.add(v["id"])
    return vals


def load_tag_values(path_tail: str) -> set[str]:
    vals: set[str] = set()
    for base in [ROOT / "src/main/resources", ROOT / "src/main/generated"]:
        p = base / path_tail
        if p.exists():
            vals |= extract_tag_values(load_json(p))
    return vals


def is_expected_pickaxe(block_id: str) -> bool:
    if any(s in block_id for s in TOOL_TAG_EXEMPT_SUBSTRINGS):
        return False
    return any(s in block_id for s in STONEISH_SUBSTRINGS)


def recipe_result_ids(obj: Any) -> set[str]:
    out: set[str] = set()
    if not isinstance(obj, dict):
        return out
    result = obj.get("result")
    if isinstance(result, str):
        out.add(result)
    elif isinstance(result, dict):
        for k in ("item", "id"):
            if isinstance(result.get(k), str):
                out.add(result[k])
    return out


def walk_ids(obj: Any) -> Iterable[str]:
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in {"item", "id", "result"} and isinstance(v, str) and ":" in v:
                yield v
            yield from walk_ids(v)
    elif isinstance(obj, list):
        for x in obj:
            yield from walk_ids(x)


def recipe_input_ids(obj: Any) -> set[str]:
    # Gather all IDs, then subtract outputs.
    ids = set(walk_ids(obj))
    return ids - recipe_result_ids(obj)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    blocks = parse_registered_blocks()

    write_csv(
        "registered_blocks.csv",
        [{"block": b} for b in sorted(blocks)],
        ["block"],
    )

    missing_loot = [{"block": b} for b in sorted(blocks) if not has_loot_table(b)]
    write_csv("missing_loot_tables.csv", missing_loot, ["block"])

    pickaxe_values = load_tag_values("data/minecraft/tags/blocks/mineable/pickaxe.json")
    axe_values = load_tag_values("data/minecraft/tags/blocks/mineable/axe.json")
    shovel_values = load_tag_values("data/minecraft/tags/blocks/mineable/shovel.json")
    hoe_values = load_tag_values("data/minecraft/tags/blocks/mineable/hoe.json")
    needs_stone = load_tag_values("data/minecraft/tags/blocks/needs_stone_tool.json")
    needs_iron = load_tag_values("data/minecraft/tags/blocks/needs_iron_tool.json")
    needs_diamond = load_tag_values("data/minecraft/tags/blocks/needs_diamond_tool.json")

    missing_pickaxe = [
        {"block": b, "reason": "stone-like by name and not exempt, but absent from minecraft:mineable/pickaxe"}
        for b in sorted(blocks)
        if is_expected_pickaxe(b) and f"{MODID}:{b}" not in pickaxe_values
    ]
    write_csv("missing_expected_pickaxe_tags.csv", missing_pickaxe, ["block", "reason"])

    all_tool_values = pickaxe_values | axe_values | shovel_values | hoe_values
    invalid_tool_refs = [
        {"tag_value": v, "problem": "blockus ID in tool tag but not registered by parsed BlockusBlocks.java"}
        for v in sorted(all_tool_values)
        if v.startswith(f"{MODID}:") and v.split(":", 1)[1] not in blocks
    ]
    write_csv("invalid_tool_tag_references.csv", invalid_tool_refs, ["tag_value", "problem"])

    recipe_rows = []
    stale_recipe_outputs = []
    bad_recipe_refs = []
    recipe_outputs: set[str] = set()

    for p in iter_json_files("src/main/generated/data/blockus/recipes"):
        obj = load_json(p)
        rel = str(p.relative_to(ROOT)).replace("\\", "/")
        if isinstance(obj, dict) and "__parse_error__" in obj:
            bad_recipe_refs.append({"recipe": rel, "id": "", "problem": f"JSON parse error: {obj['__parse_error__']}"})
            continue
        outs = recipe_result_ids(obj)
        inputs = recipe_input_ids(obj)
        recipe_outputs |= outs
        for rid in outs:
            if rid.startswith(f"{MODID}:") and rid.split(":", 1)[1] not in blocks:
                stale_recipe_outputs.append({"recipe": rel, "result": rid, "problem": "result is not a currently parsed registered block"})
        for iid in sorted(inputs):
            if iid.startswith(f"{MODID}:") and iid.split(":", 1)[1] not in blocks:
                bad_recipe_refs.append({"recipe": rel, "id": iid, "problem": "blockus ingredient/reference not registered"})
            elif iid in KNOWN_NOT_1_20_1:
                bad_recipe_refs.append({"recipe": rel, "id": iid, "problem": "known not to exist in vanilla Minecraft 1.20.1"})
        recipe_rows.append({
            "recipe": rel,
            "outputs": ";".join(sorted(outs)),
            "inputs": ";".join(sorted(inputs)),
        })

    write_csv("recipe_index.csv", recipe_rows, ["recipe", "outputs", "inputs"])
    write_csv("stale_recipe_outputs.csv", stale_recipe_outputs, ["recipe", "result", "problem"])
    write_csv("invalid_recipe_references.csv", bad_recipe_refs, ["recipe", "id", "problem"])

    no_recipe_rows = []
    for b in sorted(blocks):
        full = f"{MODID}:{b}"
        if full not in recipe_outputs:
            reason = "possibly intentional"
            if any(x in b for x in ("_lit", "redstone_lamp_lit")):
                reason = "likely intentional: lit/state variant"
            elif "wall" in b or "slab" in b or "stairs" in b:
                reason = "check: family variant should usually have crafting/stonecutting"
            elif any(x in b for x in ("button", "pressure_plate", "door", "trapdoor")):
                reason = "check: utility variant usually should have recipe"
            no_recipe_rows.append({"block": b, "reason": reason})
    write_csv("registered_blocks_without_recipe_outputs.csv", no_recipe_rows, ["block", "reason"])

    bloat_rows = []
    root_bloat_names = [
        "build_err.txt", "build_log.txt", "build_out.txt",
        "README_blockus_mining_tag_patch_v3.txt",
        "blockus_mining_tag_patch_v3_report.csv",
        "blockus_pickaxe_blocks_v3.txt", "blockus_axe_blocks_v3.txt",
    ]
    for name in root_bloat_names:
        if (ROOT / name).exists():
            bloat_rows.append({"path": name, "recommendation": "remove from repo; generated/debug artifact"})
    if (ROOT / "src/main/generated/data/minecraft/tags/block").exists():
        bloat_rows.append({"path": "src/main/generated/data/minecraft/tags/block", "recommendation": "remove singular 1.21-style/incorrect duplicate tags for 1.20.1"})
    write_csv("bloat_candidates.csv", bloat_rows, ["path", "recommendation"])

    summary = [
        f"Registered blocks parsed: {len(blocks)}",
        f"Missing loot tables: {len(missing_loot)}",
        f"Missing expected pickaxe tags: {len(missing_pickaxe)}",
        f"Invalid tool tag references: {len(invalid_tool_refs)}",
        f"Stale recipe outputs: {len(stale_recipe_outputs)}",
        f"Invalid recipe references: {len(bad_recipe_refs)}",
        f"Registered blocks without recipe outputs: {len(no_recipe_rows)}",
        f"Bloat candidates: {len(bloat_rows)}",
        "",
        "Review CSVs in audit_reports/. The recipe/no-recipe report includes possible-intentional blocks, so treat it as a checklist, not a blind delete list.",
    ]
    (OUT / "summary.txt").write_text("\n".join(summary), encoding="utf-8")
    print("\n".join(summary))


if __name__ == "__main__":
    main()
