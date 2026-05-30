from pathlib import Path
import json
import shutil

root = Path.cwd()
recipes = root / "src/main/generated/data/blockus/recipes"
recipes.mkdir(parents=True, exist_ok=True)

java_file = root / "src/main/java/com/brand/blockus/itemgroups/content/BuildingBlocksGroup.java"
if not java_file.exists():
    raise SystemExit(f"Could not find {java_file}")

text = java_file.read_text(encoding="utf-8")
if "POLISHED_AMETHYST" not in text or "AMETHYST_LAMP" not in text:
    amethyst_section = (
        "// Amethyst "
        "addBssw(entries, POLISHED_AMETHYST); "
        "addBssw(entries, AMETHYST_BRICKS); "
        "entries.accept(CHISELED_AMETHYST); "
        "entries.accept(AMETHYST_PILLAR); "
        "entries.accept(AMETHYST_LANTERN); "
        "entries.accept(AMETHYST_LANTERN_BLOCK); "
        "entries.accept(AMETHYST_LAMP); "
    )
    marker = "// Obsidian "
    if marker not in text:
        raise SystemExit("Could not find insertion marker '// Obsidian ' in BuildingBlocksGroup.java")
    text = text.replace(marker, amethyst_section + marker, 1)
    java_file.write_text(text, encoding="utf-8")
    print("Updated BuildingBlocksGroup.java with Amethyst creative tab entries.")
else:
    print("BuildingBlocksGroup.java already appears to contain Amethyst entries.")

# JSON helpers

def write_json(name, data):
    path = recipes / name
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {path.relative_to(root)}")

# --- Mossy Tuff variant recipes: exact registered IDs use singular brick for slab/stairs/wall ---
write_json("mossy_tuff_brick_slab.json", {
    "type": "minecraft:crafting_shaped",
    "category": "building",
    "pattern": ["###"],
    "key": {"#": {"item": "blockus:mossy_tuff_bricks"}},
    "result": {"item": "blockus:mossy_tuff_brick_slab", "count": 6}
})
write_json("mossy_tuff_brick_stairs.json", {
    "type": "minecraft:crafting_shaped",
    "category": "building",
    "pattern": ["#  ", "## ", "###"],
    "key": {"#": {"item": "blockus:mossy_tuff_bricks"}},
    "result": {"item": "blockus:mossy_tuff_brick_stairs", "count": 4}
})
write_json("mossy_tuff_brick_wall.json", {
    "type": "minecraft:crafting_shaped",
    "category": "building",
    "pattern": ["###", "###"],
    "key": {"#": {"item": "blockus:mossy_tuff_bricks"}},
    "result": {"item": "blockus:mossy_tuff_brick_wall", "count": 6}
})
write_json("mossy_tuff_brick_slab_from_mossy_tuff_bricks_stonecutting.json", {
    "type": "minecraft:stonecutting",
    "ingredient": {"item": "blockus:mossy_tuff_bricks"},
    "result": "blockus:mossy_tuff_brick_slab",
    "count": 2
})
write_json("mossy_tuff_brick_stairs_from_mossy_tuff_bricks_stonecutting.json", {
    "type": "minecraft:stonecutting",
    "ingredient": {"item": "blockus:mossy_tuff_bricks"},
    "result": "blockus:mossy_tuff_brick_stairs",
    "count": 1
})
write_json("mossy_tuff_brick_wall_from_mossy_tuff_bricks_stonecutting.json", {
    "type": "minecraft:stonecutting",
    "ingredient": {"item": "blockus:mossy_tuff_bricks"},
    "result": "blockus:mossy_tuff_brick_wall",
    "count": 1
})

# Remove earlier wrong plural-ID recipe files, if present.
wrong_mossy_files = [
    "mossy_tuff_bricks_slab.json",
    "mossy_tuff_bricks_stairs.json",
    "mossy_tuff_bricks_wall.json",
    "mossy_tuff_bricks_slab_from_mossy_tuff_bricks_stonecutting.json",
    "mossy_tuff_bricks_stairs_from_mossy_tuff_bricks_stonecutting.json",
    "mossy_tuff_bricks_wall_from_mossy_tuff_bricks_stonecutting.json",
]
for fn in wrong_mossy_files:
    p = recipes / fn
    if p.exists():
        p.unlink()
        print(f"Deleted wrong plural-ID recipe {p.relative_to(root)}")

# --- Amethyst family recipes ---
# Official-ish Blockus lamp recipe: 4 amethyst shards around redstone dust.
write_json("amethyst_lamp.json", {
    "type": "minecraft:crafting_shaped",
    "category": "redstone",
    "pattern": [" A ", "ARA", " A "],
    "key": {
        "A": {"item": "minecraft:amethyst_shard"},
        "R": {"item": "minecraft:redstone"}
    },
    "result": {"item": "blockus:amethyst_lamp", "count": 1}
})
write_json("polished_amethyst.json", {
    "type": "minecraft:crafting_shaped",
    "category": "building",
    "pattern": ["##", "##"],
    "key": {"#": {"item": "minecraft:amethyst_block"}},
    "result": {"item": "blockus:polished_amethyst", "count": 4}
})
write_json("amethyst_bricks.json", {
    "type": "minecraft:crafting_shaped",
    "category": "building",
    "pattern": ["##", "##"],
    "key": {"#": {"item": "blockus:polished_amethyst"}},
    "result": {"item": "blockus:amethyst_bricks", "count": 4}
})
write_json("chiseled_amethyst_from_amethyst_bricks_stonecutting.json", {
    "type": "minecraft:stonecutting",
    "ingredient": {"item": "blockus:amethyst_bricks"},
    "result": "blockus:chiseled_amethyst",
    "count": 1
})
write_json("amethyst_pillar_from_amethyst_bricks_stonecutting.json", {
    "type": "minecraft:stonecutting",
    "ingredient": {"item": "blockus:amethyst_bricks"},
    "result": "blockus:amethyst_pillar",
    "count": 1
})
write_json("amethyst_lantern.json", {
    "type": "minecraft:crafting_shaped",
    "category": "decorations",
    "pattern": [" A ", "ALA", " A "],
    "key": {
        "A": {"item": "minecraft:amethyst_shard"},
        "L": {"item": "minecraft:lantern"}
    },
    "result": {"item": "blockus:amethyst_lantern", "count": 1}
})
write_json("amethyst_lantern_block.json", {
    "type": "minecraft:crafting_shaped",
    "category": "decorations",
    "pattern": [" A ", "ALA", " A "],
    "key": {
        "A": {"item": "minecraft:amethyst_block"},
        "L": {"item": "minecraft:lantern"}
    },
    "result": {"item": "blockus:amethyst_lantern_block", "count": 1}
})

# Bundle convenience recipes in case previous generated cleanup removed them.
write_json("polished_amethyst_slab.json", {
    "type": "minecraft:crafting_shaped", "category": "building", "pattern": ["###"],
    "key": {"#": {"item": "blockus:polished_amethyst"}},
    "result": {"item": "blockus:polished_amethyst_slab", "count": 6}
})
write_json("polished_amethyst_stairs.json", {
    "type": "minecraft:crafting_shaped", "category": "building", "pattern": ["#  ", "## ", "###"],
    "key": {"#": {"item": "blockus:polished_amethyst"}},
    "result": {"item": "blockus:polished_amethyst_stairs", "count": 4}
})
write_json("polished_amethyst_wall.json", {
    "type": "minecraft:crafting_shaped", "category": "building", "pattern": ["###", "###"],
    "key": {"#": {"item": "blockus:polished_amethyst"}},
    "result": {"item": "blockus:polished_amethyst_wall", "count": 6}
})
write_json("amethyst_brick_slab.json", {
    "type": "minecraft:crafting_shaped", "category": "building", "pattern": ["###"],
    "key": {"#": {"item": "blockus:amethyst_bricks"}},
    "result": {"item": "blockus:amethyst_brick_slab", "count": 6}
})
write_json("amethyst_brick_stairs.json", {
    "type": "minecraft:crafting_shaped", "category": "building", "pattern": ["#  ", "## ", "###"],
    "key": {"#": {"item": "blockus:amethyst_bricks"}},
    "result": {"item": "blockus:amethyst_brick_stairs", "count": 4}
})
write_json("amethyst_brick_wall.json", {
    "type": "minecraft:crafting_shaped", "category": "building", "pattern": ["###", "###"],
    "key": {"#": {"item": "blockus:amethyst_bricks"}},
    "result": {"item": "blockus:amethyst_brick_wall", "count": 6}
})

print("\nPatch complete.")
print("Next:")
print("  py .\\audit_blockus_bundle_aware_v2.py")
print("  .\\gradlew.bat clean build")
print("Then test /give @s blockus:amethyst_lamp and JEI/creative search.")
