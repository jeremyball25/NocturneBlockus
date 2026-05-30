#!/usr/bin/env python3
from pathlib import Path
import json
import sys

ROOT = Path.cwd()

def write_json(rel, data):
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {rel}")

def patch_building_blocks_group():
    path = ROOT / "src/main/java/com/brand/blockus/itemgroups/content/BuildingBlocksGroup.java"
    if not path.exists():
        print(f"WARNING: missing {path}")
        return

    text = path.read_text(encoding="utf-8")

    if "POLISHED_AMETHYST" in text and "AMETHYST_LANTERN_BLOCK" in text:
        print("Amethyst creative-tab entries already present; skipped Java patch.")
        return

    # The source is currently minified into one long line, so use a compact marker.
    marker = "entries.accept(POLISHED_SCULK_BUTTON); // Obsidian"
    insert = (
        "entries.accept(POLISHED_SCULK_BUTTON); "
        "// Amethyst "
        "addBssw(entries, POLISHED_AMETHYST); "
        "addBssw(entries, AMETHYST_BRICKS); "
        "entries.accept(CHISELED_AMETHYST); "
        "entries.accept(AMETHYST_PILLAR); "
        "entries.accept(AMETHYST_LAMP); "
        "entries.accept(AMETHYST_LANTERN); "
        "entries.accept(AMETHYST_LANTERN_BLOCK); "
        "// Obsidian"
    )

    if marker not in text:
        print("WARNING: Java marker not found; did not patch BuildingBlocksGroup.java")
        print("Expected marker:")
        print(marker)
        return

    text = text.replace(marker, insert, 1)
    path.write_text(text, encoding="utf-8")
    print("Patched BuildingBlocksGroup.java with Amethyst creative-tab entries.")

def main():
    # 1. Amethyst visibility in the custom Blockus creative tab.
    patch_building_blocks_group()

    # 2. Sturdy Deepslate recipe: rewrite cleanly, without BOM.
    write_json("src/main/generated/data/blockus/recipes/sturdy_deepslate.json", {
        "type": "minecraft:crafting_shaped",
        "category": "building",
        "pattern": [
            "X#X",
            "# #",
            "X#X"
        ],
        "key": {
            "#": { "item": "minecraft:deepslate" },
            "X": { "item": "minecraft:cobbled_deepslate" }
        },
        "result": {
            "item": "blockus:sturdy_deepslate",
            "count": 2
        }
    })

    # 3. Mossy Tuff Bricks base recipes.
    # Uses blockus:tuff_tiles because vanilla 1.20.1 does not include minecraft:tuff_bricks.
    write_json("src/main/generated/data/blockus/recipes/mossy_tuff_bricks_from_moss_block.json", {
        "type": "minecraft:crafting_shapeless",
        "category": "building",
        "group": "mossy_tuff_bricks",
        "ingredients": [
            { "item": "blockus:tuff_tiles" },
            { "item": "minecraft:moss_block" }
        ],
        "result": { "item": "blockus:mossy_tuff_bricks" }
    })

    write_json("src/main/generated/data/blockus/recipes/mossy_tuff_bricks_from_vine.json", {
        "type": "minecraft:crafting_shapeless",
        "category": "building",
        "group": "mossy_tuff_bricks",
        "ingredients": [
            { "item": "blockus:tuff_tiles" },
            { "item": "minecraft:vine" }
        ],
        "result": { "item": "blockus:mossy_tuff_bricks" }
    })

    # 4. Mossy Tuff Bricks sub-block recipes.
    write_json("src/main/generated/data/blockus/recipes/mossy_tuff_bricks_slab.json", {
        "type": "minecraft:crafting_shaped",
        "category": "building",
        "group": "mossy_tuff_bricks",
        "pattern": ["###"],
        "key": { "#": { "item": "blockus:mossy_tuff_bricks" } },
        "result": { "item": "blockus:mossy_tuff_bricks_slab", "count": 6 }
    })

    write_json("src/main/generated/data/blockus/recipes/mossy_tuff_bricks_stairs.json", {
        "type": "minecraft:crafting_shaped",
        "category": "building",
        "group": "mossy_tuff_bricks",
        "pattern": ["#  ", "## ", "###"],
        "key": { "#": { "item": "blockus:mossy_tuff_bricks" } },
        "result": { "item": "blockus:mossy_tuff_bricks_stairs", "count": 4 }
    })

    write_json("src/main/generated/data/blockus/recipes/mossy_tuff_brick_wall.json", {
        "type": "minecraft:crafting_shaped",
        "category": "building",
        "group": "mossy_tuff_bricks",
        "pattern": ["###", "###"],
        "key": { "#": { "item": "blockus:mossy_tuff_bricks" } },
        "result": { "item": "blockus:mossy_tuff_brick_wall", "count": 6 }
    })

    write_json("src/main/generated/data/blockus/recipes/mossy_tuff_bricks_slab_from_mossy_tuff_bricks_stonecutting.json", {
        "type": "minecraft:stonecutting",
        "ingredient": { "item": "blockus:mossy_tuff_bricks" },
        "result": "blockus:mossy_tuff_bricks_slab",
        "count": 2
    })

    write_json("src/main/generated/data/blockus/recipes/mossy_tuff_bricks_stairs_from_mossy_tuff_bricks_stonecutting.json", {
        "type": "minecraft:stonecutting",
        "ingredient": { "item": "blockus:mossy_tuff_bricks" },
        "result": "blockus:mossy_tuff_bricks_stairs"
    })

    write_json("src/main/generated/data/blockus/recipes/mossy_tuff_brick_wall_from_mossy_tuff_bricks_stonecutting.json", {
        "type": "minecraft:stonecutting",
        "ingredient": { "item": "blockus:mossy_tuff_bricks" },
        "result": "blockus:mossy_tuff_brick_wall"
    })

    print()
    print("Done. This patch intentionally does NOT delete or edit lit redstone lamp state blocks/recipes.")
    print("Next: py .\\audit_blockus_bundle_aware_v2.py (if present), then .\\gradlew.bat clean build")

if __name__ == "__main__":
    main()
