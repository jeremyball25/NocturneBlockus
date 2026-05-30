
from pathlib import Path
import json
import shutil

ROOT = Path.cwd()
RECIPES = ROOT / "src/main/generated/data/blockus/recipes"
RECIPES.mkdir(parents=True, exist_ok=True)

REPORT = []

def write_json(path: Path, data: dict):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    REPORT.append(f"wrote {path.relative_to(ROOT)}")

def remove_if_exists(path: Path):
    if path.exists():
        path.unlink()
        REPORT.append(f"removed {path.relative_to(ROOT)}")

def recipe_file(name: str) -> Path:
    return RECIPES / f"{name}.json"

def stonecut(name: str, ingredient: str, result: str, count: int = 1):
    write_json(recipe_file(name), {
        "type": "minecraft:stonecutting",
        "ingredient": {"item": ingredient},
        "result": result,
        "count": count
    })

def shaped(name: str, pattern, key, result: str, count: int = 1):
    write_json(recipe_file(name), {
        "type": "minecraft:crafting_shaped",
        "pattern": pattern,
        "key": key,
        "result": {"item": result, **({"count": count} if count != 1 else {})}
    })

def shapeless(name: str, ingredients, result: str, count: int = 1):
    write_json(recipe_file(name), {
        "type": "minecraft:crafting_shapeless",
        "ingredients": [{"item": i} for i in ingredients],
        "result": {"item": result, **({"count": count} if count != 1 else {})}
    })

def smelting(name: str, ingredient: str, result: str, xp: float = 0.1, time: int = 200):
    write_json(recipe_file(name), {
        "type": "minecraft:smelting",
        "ingredient": {"item": ingredient},
        "result": result,
        "experience": xp,
        "cookingtime": time
    })

def replace_id(id_: str) -> str:
    return id_.replace("bricks", "brick").replace("tiles", "tile").replace("_block", "").replace("_planks", "")

def bssw_ids(base_id: str, wall=True):
    stem = replace_id(base_id)
    ids = [base_id, f"{stem}_slab", f"{stem}_stairs"]
    if wall:
        ids.append(f"{stem}_wall")
    return ids

def bssw_stonecutter(source: str, base_id: str, *, include_wall=True, source_label=None, also_from_base=True):
    # Restore direct stonecutting from the source block into the whole family.
    stem = replace_id(base_id)
    label = source_label or source.split(':', 1)[-1]
    outputs = [(base_id, 1), (f"{stem}_slab", 2), (f"{stem}_stairs", 1)]
    if include_wall:
        outputs.append((f"{stem}_wall", 1))
    for out, count in outputs:
        if out != source:
            stonecut(f"{out}_from_{label}_stonecutting", source, f"blockus:{out}", count)
    # Restore base-block-to-shape stonecutting too, which is what JEI users usually expect.
    if also_from_base:
        base_item = f"blockus:{base_id}"
        base_label = base_id
        for out, count in outputs[1:]:
            stonecut(f"{out}_from_{base_label}_stonecutting", base_item, f"blockus:{out}", count)

def single_stonecutter(source: str, outputs, source_label=None):
    label = source_label or source.split(':', 1)[-1]
    for out, count in outputs:
        stonecut(f"{out}_from_{label}_stonecutting", source, f"blockus:{out}", count)

# Clean up known wrong plural mossy filenames from earlier patches.
for bad in [
    "mossy_tuff_bricks_slab", "mossy_tuff_bricks_stairs", "mossy_tuff_bricks_wall",
    "mossy_tuff_bricks_slab_from_mossy_tuff_bricks_stonecutting",
    "mossy_tuff_bricks_stairs_from_mossy_tuff_bricks_stonecutting",
    "mossy_tuff_bricks_wall_from_mossy_tuff_bricks_stonecutting",
]:
    remove_if_exists(recipe_file(bad))

# Base crafting recipes / entry points.
shapeless("mossy_tuff_bricks_from_moss_block", ["blockus:tuff_tiles", "minecraft:moss_block"], "blockus:mossy_tuff_bricks", 1)
shapeless("mossy_tuff_bricks_from_vine", ["blockus:tuff_tiles", "minecraft:vine"], "blockus:mossy_tuff_bricks", 1)
shaped("tuff_tiles", ["TT", "TT"], {"T": {"item": "minecraft:tuff"}}, "blockus:tuff_tiles", 4)
smelting("cracked_tuff_bricks", "blockus:tuff_tiles", "blockus:cracked_tuff_bricks")
shaped("cobbled_deepslate_bricks", ["CC", "CC"], {"C": {"item": "minecraft:cobbled_deepslate"}}, "blockus:cobbled_deepslate_bricks", 4)
shapeless("mossy_deepslate_bricks_from_moss_block", ["minecraft:deepslate_bricks", "minecraft:moss_block"], "blockus:mossy_deepslate_bricks", 1)
shapeless("mossy_deepslate_bricks_from_vine", ["minecraft:deepslate_bricks", "minecraft:vine"], "blockus:mossy_deepslate_bricks", 1)
shaped("polished_sculk", ["SS", "SS"], {"S": {"item": "minecraft:sculk"}}, "blockus:polished_sculk", 4)
shaped("sculk_bricks", ["SS", "SS"], {"S": {"item": "blockus:polished_sculk"}}, "blockus:sculk_bricks", 4)
shaped("obsidian_bricks", ["OO", "OO"], {"O": {"item": "minecraft:obsidian"}}, "blockus:obsidian_bricks", 4)
shaped("snow_bricks", ["SS", "SS"], {"S": {"item": "minecraft:snow_block"}}, "blockus:snow_bricks", 4)
shaped("blaze_bricks", ["NNN", "NBN", "NNN"], {"N": {"item": "minecraft:nether_bricks"}, "B": {"item": "minecraft:blaze_powder"}}, "blockus:blaze_bricks", 8)
shaped("polished_netherrack", ["NN", "NN"], {"N": {"item": "minecraft:netherrack"}}, "blockus:polished_netherrack", 4)
shaped("bluestone", ["SSS", "SLS", "SSS"], {"S": {"item": "minecraft:stone"}, "L": {"item": "minecraft:lapis_lazuli"}}, "blockus:bluestone", 8)
shaped("polished_bluestone", ["BB", "BB"], {"B": {"item": "blockus:bluestone"}}, "blockus:polished_bluestone", 4)
shaped("bluestone_bricks", ["BB", "BB"], {"B": {"item": "blockus:bluestone"}}, "blockus:bluestone_bricks", 4)
shaped("polished_viridite", ["VV", "VV"], {"V": {"item": "blockus:viridite"}}, "blockus:polished_viridite", 4)
shaped("viridite_bricks", ["VV", "VV"], {"V": {"item": "blockus:viridite"}}, "blockus:viridite_bricks", 4)

# Restore BSSW stonecutter families.
bssw_stonecutter("minecraft:tuff", "tuff_tiles")
bssw_stonecutter("blockus:tuff_tiles", "mossy_tuff_bricks", source_label="tuff_tiles")
bssw_stonecutter("minecraft:cobbled_deepslate", "cobbled_deepslate_bricks")
bssw_stonecutter("minecraft:deepslate_bricks", "mossy_deepslate_bricks")
bssw_stonecutter("minecraft:sculk", "polished_sculk")
bssw_stonecutter("blockus:polished_sculk", "sculk_bricks")
bssw_stonecutter("minecraft:obsidian", "obsidian_bricks")
bssw_stonecutter("blockus:obsidian_bricks", "small_obsidian_bricks")
bssw_stonecutter("minecraft:snow_block", "snow_bricks")
bssw_stonecutter("minecraft:magma_block", "magma_bricks")
bssw_stonecutter("blockus:magma_bricks", "small_magma_bricks")
bssw_stonecutter("blockus:blaze_bricks", "blaze_bricks", source_label="blaze_bricks", also_from_base=False)
bssw_stonecutter("minecraft:netherrack", "polished_netherrack")
bssw_stonecutter("minecraft:netherrack", "netherrack_bricks")
bssw_stonecutter("blockus:bluestone", "bluestone", source_label="bluestone", also_from_base=False)
bssw_stonecutter("blockus:bluestone", "polished_bluestone")
bssw_stonecutter("blockus:bluestone", "bluestone_bricks")
bssw_stonecutter("blockus:bluestone_bricks", "small_bluestone_bricks")
bssw_stonecutter("blockus:bluestone_bricks", "bluestone_tiles")
bssw_stonecutter("blockus:viridite", "viridite", source_label="viridite", also_from_base=False)
bssw_stonecutter("blockus:viridite", "polished_viridite")
bssw_stonecutter("blockus:viridite", "viridite_bricks")
bssw_stonecutter("blockus:viridite_bricks", "small_viridite_bricks")
bssw_stonecutter("blockus:viridite_bricks", "viridite_tiles")
bssw_stonecutter("minecraft:purpur_block", "purpur_bricks")
bssw_stonecutter("minecraft:purpur_block", "small_purpur_bricks")
bssw_stonecutter("minecraft:purpur_block", "polished_purpur")
bssw_stonecutter("blockus:phantom_purpur_block", "phantom_purpur_block", include_wall=False, source_label="phantom_purpur_block", also_from_base=False)
bssw_stonecutter("blockus:phantom_purpur_block", "phantom_purpur_bricks")
bssw_stonecutter("blockus:phantom_purpur_bricks", "small_phantom_purpur_bricks")
bssw_stonecutter("blockus:phantom_purpur_block", "polished_phantom_purpur")

# Ice is not BSSW but has a small family.
single_stonecutter("minecraft:ice", [("ice_bricks", 1), ("ice_brick_wall", 1), ("ice_pillar", 1)], source_label="ice")
single_stonecutter("blockus:ice_bricks", [("ice_brick_wall", 1), ("ice_pillar", 1)], source_label="ice_bricks")

# Single decorative variants that were often removed by stale-output cleanup.
single_stonecutter("minecraft:tuff", [
    ("cracked_tuff_bricks", 1), ("carved_tuff_bricks", 1), ("herringbone_tuff_bricks", 1),
    ("tuff_circular_paving", 1), ("tuff_pillar", 1),
], source_label="tuff")
single_stonecutter("blockus:tuff_tiles", [
    ("cracked_tuff_bricks", 1), ("carved_tuff_bricks", 1), ("herringbone_tuff_bricks", 1),
    ("tuff_circular_paving", 1), ("tuff_pillar", 1),
], source_label="tuff_tiles")
single_stonecutter("minecraft:deepslate_bricks", [
    ("deepslate_pillar", 1), ("herringbone_deepslate_bricks", 1), ("deepslate_circular_paving", 1),
], source_label="deepslate_bricks")
single_stonecutter("blockus:sculk_bricks", [("chiseled_sculk_bricks", 1), ("sculk_pillar", 1)], source_label="sculk_bricks")
single_stonecutter("blockus:obsidian_bricks", [
    ("cracked_obsidian_bricks", 1), ("obsidian_pillar", 1), ("obsidian_circular_paving", 1),
], source_label="obsidian_bricks")
single_stonecutter("blockus:snow_bricks", [("snow_pillar", 1)], source_label="snow_bricks")
single_stonecutter("blockus:blaze_bricks", [("blaze_pillar", 1)], source_label="blaze_bricks")
single_stonecutter("blockus:polished_netherrack", [("netherrack_circular_paving", 1)], source_label="polished_netherrack")

# Bluestone / Viridite decorative derivatives.
single_stonecutter("blockus:bluestone", [("bluestone_pillar", 1)], source_label="bluestone")
single_stonecutter("blockus:bluestone_bricks", [
    ("chiseled_bluestone", 1), ("chiseled_bluestone_bricks", 1), ("chiseled_bluestone_pillar", 1),
    ("bluestone_squares", 1), ("bluestone_circular_paving", 1), ("bluestone_lines", 1),
], source_label="bluestone_bricks")
single_stonecutter("blockus:viridite", [("viridite_pillar", 1)], source_label="viridite")
single_stonecutter("blockus:viridite_bricks", [
    ("chiseled_viridite", 1), ("chiseled_viridite_bricks", 1), ("chiseled_viridite_pillar", 1),
    ("viridite_squares", 1), ("viridite_circular_paving", 1), ("viridite_lines", 1),
], source_label="viridite_bricks")

# Optional normal crafting for slabs/stairs/walls from base blocks; useful for JEI even if stonecutter is the main route.
def slab_stair_wall_crafting(base_id: str, include_wall=True):
    stem = replace_id(base_id)
    base = f"blockus:{base_id}"
    shaped(f"{stem}_slab", ["BBB"], {"B": {"item": base}}, f"blockus:{stem}_slab", 6)
    shaped(f"{stem}_stairs", ["B  ", "BB ", "BBB"], {"B": {"item": base}}, f"blockus:{stem}_stairs", 4)
    if include_wall:
        shaped(f"{stem}_wall", ["BBB", "BBB"], {"B": {"item": base}}, f"blockus:{stem}_wall", 6)

for fam, wall in [
    ("tuff_tiles", True), ("mossy_tuff_bricks", True), ("cobbled_deepslate_bricks", True), ("mossy_deepslate_bricks", True),
    ("polished_sculk", True), ("sculk_bricks", True), ("obsidian_bricks", True), ("small_obsidian_bricks", True),
    ("snow_bricks", True), ("magma_bricks", True), ("small_magma_bricks", True), ("blaze_bricks", True),
    ("polished_netherrack", True), ("netherrack_bricks", True), ("bluestone", True), ("polished_bluestone", True),
    ("bluestone_bricks", True), ("small_bluestone_bricks", True), ("bluestone_tiles", True),
    ("viridite", True), ("polished_viridite", True), ("viridite_bricks", True), ("small_viridite_bricks", True), ("viridite_tiles", True),
    ("purpur_bricks", True), ("small_purpur_bricks", True), ("polished_purpur", True),
    ("phantom_purpur_block", False), ("phantom_purpur_bricks", True), ("small_phantom_purpur_bricks", True), ("polished_phantom_purpur", True),
]:
    slab_stair_wall_crafting(fam, include_wall=wall)

# Ice slab/stairs do not exist in this slim source, so only wall/pillar recipes are generated above.

report_path = ROOT / "blockus_restore_stonecutter_recipes_report.txt"
report_path.write_text("Restored/rewrote recipe files:\n" + "\n".join(REPORT) + "\n", encoding="utf-8")
print(f"Restored/rewrote {sum(1 for r in REPORT if r.startswith('wrote '))} recipes/files.")
print(f"Removed {sum(1 for r in REPORT if r.startswith('removed '))} obsolete wrong-name recipes/files.")
print(f"Report: {report_path}")
print("Next: py .\\audit_blockus_bundle_aware_v2.py, then .\\gradlew.bat clean build")
