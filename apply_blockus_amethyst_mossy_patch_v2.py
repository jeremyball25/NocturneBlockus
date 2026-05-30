
from pathlib import Path
import json

ROOT = Path.cwd()
recipes = ROOT / "src/main/generated/data/blockus/recipes"
building_group = ROOT / "src/main/java/com/brand/blockus/itemgroups/content/BuildingBlocksGroup.java"

if not building_group.exists():
    raise SystemExit(f"Could not find {building_group}")
if not recipes.exists():
    raise SystemExit(f"Could not find recipe folder: {recipes}")

def write_json(path: Path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {path}")

# ---------------------------------------------------------------------------
# 1) Add Amethyst family to the custom creative tab.
#    The blocks are registered in BlockusBlocks, but the slim BuildingBlocksGroup
#    omitted the amethyst section. That makes them easy to miss in creative/JEI.
# ---------------------------------------------------------------------------
text = building_group.read_text(encoding="utf-8-sig")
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
if "entries.accept(AMETHYST_LAMP)" not in text:
    marker = "// Obsidian "
    if marker not in text:
        raise SystemExit("Could not find '// Obsidian' insertion marker in BuildingBlocksGroup.java")
    text = text.replace(marker, amethyst_section + marker, 1)
    building_group.write_text(text, encoding="utf-8")
    print("Added Amethyst blocks to BuildingBlocksGroup.java")
else:
    print("Amethyst entries already present in BuildingBlocksGroup.java")

# ---------------------------------------------------------------------------
# 2) Mossy Tuff Brick variants: the actual registered IDs are singularized by
#    BlockFactory.replaceId():
#      mossy_tuff_bricks -> mossy_tuff_brick_slab/stairs/wall
# ---------------------------------------------------------------------------
# Remove wrong plural-output recipe files that earlier patches may have created.
wrong_files = [
    "mossy_tuff_bricks_slab.json",
    "mossy_tuff_bricks_stairs.json",
    "mossy_tuff_bricks_wall.json",
    "mossy_tuff_bricks_slab_from_mossy_tuff_bricks_stonecutting.json",
    "mossy_tuff_bricks_stairs_from_mossy_tuff_bricks_stonecutting.json",
    "mossy_tuff_bricks_wall_from_mossy_tuff_bricks_stonecutting.json",
]
for name in wrong_files:
    p = recipes / name
    if p.exists():
        p.unlink()
        print(f"Deleted wrong plural recipe {p}")

# Base mossy bricks recipes, kept vanilla-1.20.1-safe by using blockus:tuff_tiles.
write_json(recipes / "mossy_tuff_bricks_from_moss_block.json", {
  "type": "minecraft:crafting_shapeless",
  "ingredients": [
    {"item": "blockus:tuff_tiles"},
    {"item": "minecraft:moss_block"}
  ],
  "result": {"item": "blockus:mossy_tuff_bricks"}
})
write_json(recipes / "mossy_tuff_bricks_from_vine.json", {
  "type": "minecraft:crafting_shapeless",
  "ingredients": [
    {"item": "blockus:tuff_tiles"},
    {"item": "minecraft:vine"}
  ],
  "result": {"item": "blockus:mossy_tuff_bricks"}
})

# Correct singular slab/stairs/wall recipes.
write_json(recipes / "mossy_tuff_brick_slab.json", {
  "type": "minecraft:crafting_shaped",
  "pattern": ["###"],
  "key": {"#": {"item": "blockus:mossy_tuff_bricks"}},
  "result": {"item": "blockus:mossy_tuff_brick_slab", "count": 6}
})
write_json(recipes / "mossy_tuff_brick_stairs.json", {
  "type": "minecraft:crafting_shaped",
  "pattern": ["#  ", "## ", "###"],
  "key": {"#": {"item": "blockus:mossy_tuff_bricks"}},
  "result": {"item": "blockus:mossy_tuff_brick_stairs", "count": 4}
})
write_json(recipes / "mossy_tuff_brick_wall.json", {
  "type": "minecraft:crafting_shaped",
  "pattern": ["###", "###"],
  "key": {"#": {"item": "blockus:mossy_tuff_bricks"}},
  "result": {"item": "blockus:mossy_tuff_brick_wall", "count": 6}
})
write_json(recipes / "mossy_tuff_brick_slab_from_mossy_tuff_bricks_stonecutting.json", {
  "type": "minecraft:stonecutting",
  "ingredient": {"item": "blockus:mossy_tuff_bricks"},
  "result": "blockus:mossy_tuff_brick_slab",
  "count": 2
})
write_json(recipes / "mossy_tuff_brick_stairs_from_mossy_tuff_bricks_stonecutting.json", {
  "type": "minecraft:stonecutting",
  "ingredient": {"item": "blockus:mossy_tuff_bricks"},
  "result": "blockus:mossy_tuff_brick_stairs",
  "count": 1
})
write_json(recipes / "mossy_tuff_brick_wall_from_mossy_tuff_bricks_stonecutting.json", {
  "type": "minecraft:stonecutting",
  "ingredient": {"item": "blockus:mossy_tuff_bricks"},
  "result": "blockus:mossy_tuff_brick_wall",
  "count": 1
})

print("\nPatch applied. Next run:")
print("  py .\\audit_blockus_bundle_aware_v2.py")
print("  .\\gradlew.bat clean build")
print("\nThen test these IDs in-game/JEI:")
print("  blockus:amethyst_lamp")
print("  blockus:amethyst_lantern")
print("  blockus:amethyst_lantern_block")
print("  blockus:chiseled_amethyst")
print("  blockus:mossy_tuff_brick_slab")
print("  blockus:mossy_tuff_brick_stairs")
