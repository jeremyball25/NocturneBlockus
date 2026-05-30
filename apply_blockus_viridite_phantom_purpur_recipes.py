from __future__ import annotations
import json
from pathlib import Path

ROOT = Path.cwd()
RECIPES = ROOT / "src/main/generated/data/blockus/recipes"
REPORT = ROOT / "blockus_viridite_phantom_purpur_recipe_patch_report.txt"


def write_json(path: Path, data: dict):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def shaped(name: str, pattern: list[str], key: dict[str, str], result: str, count: int = 1):
    write_json(RECIPES / f"{name}.json", {
        "type": "minecraft:crafting_shaped",
        "category": "building",
        "pattern": pattern,
        "key": {k: {"item": v} for k, v in key.items()},
        "result": {"item": result, "count": count}
    })


def stonecut(name: str, ingredient: str, result: str, count: int = 1):
    write_json(RECIPES / f"{name}.json", {
        "type": "minecraft:stonecutting",
        "ingredient": {"item": ingredient},
        "result": result,
        "count": count
    })


def main():
    if not RECIPES.exists():
        raise SystemExit(f"Could not find recipe directory: {RECIPES}")

    deleted = []
    # Remove all existing Phantom Purpur recipes so no derivative still points at vanilla purpur/purpur bricks.
    for path in sorted(RECIPES.glob("*phantom_purpur*.json")):
        deleted.append(path.relative_to(ROOT).as_posix())
        path.unlink()

    # Entry recipe: purpur blocks surrounding a phantom membrane -> 8 phantom purpur blocks.
    shaped(
        "phantom_purpur_block",
        ["PPP", "PMP", "PPP"],
        {"P": "minecraft:purpur_block", "M": "minecraft:phantom_membrane"},
        "blockus:phantom_purpur_block",
        8,
    )

    # Base Viridite entry recipe. This gives a craftable base material for the existing stonecutter chain.
    # Chosen to mirror the bluestone idea: stone-family base + color ingredient.
    shaped(
        "viridite",
        ["DDD", "DGD", "DDD"],
        {"D": "minecraft:deepslate", "G": "minecraft:green_dye"},
        "blockus:viridite",
        8,
    )

    # Make the entire Phantom Purpur family derive from Phantom Purpur Block via stonecutter.
    base = "blockus:phantom_purpur_block"
    phantom_outputs: list[tuple[str, str, int]] = [
        # PHANTOM_PURPUR_BLOCK BSSWBundle, includeWall(false)
        ("phantom_purpur_slab", "blockus:phantom_purpur_slab", 2),
        ("phantom_purpur_stairs", "blockus:phantom_purpur_stairs", 1),
        # PHANTOM_PURPUR_BRICKS BSSWBundle
        ("phantom_purpur_bricks", "blockus:phantom_purpur_bricks", 1),
        ("phantom_purpur_brick_slab", "blockus:phantom_purpur_brick_slab", 2),
        ("phantom_purpur_brick_stairs", "blockus:phantom_purpur_brick_stairs", 1),
        ("phantom_purpur_brick_wall", "blockus:phantom_purpur_brick_wall", 1),
        # SMALL_PHANTOM_PURPUR_BRICKS BSSWBundle
        ("small_phantom_purpur_bricks", "blockus:small_phantom_purpur_bricks", 1),
        ("small_phantom_purpur_brick_slab", "blockus:small_phantom_purpur_brick_slab", 2),
        ("small_phantom_purpur_brick_stairs", "blockus:small_phantom_purpur_brick_stairs", 1),
        ("small_phantom_purpur_brick_wall", "blockus:small_phantom_purpur_brick_wall", 1),
        # POLISHED_PHANTOM_PURPUR BSSWBundle
        ("polished_phantom_purpur", "blockus:polished_phantom_purpur", 1),
        ("polished_phantom_purpur_slab", "blockus:polished_phantom_purpur_slab", 2),
        ("polished_phantom_purpur_stairs", "blockus:polished_phantom_purpur_stairs", 1),
        ("polished_phantom_purpur_wall", "blockus:polished_phantom_purpur_wall", 1),
        # Loose phantom purpur variants
        ("phantom_purpur_pillar", "blockus:phantom_purpur_pillar", 1),
        ("chiseled_phantom_purpur", "blockus:chiseled_phantom_purpur", 1),
        ("phantom_purpur_squares", "blockus:phantom_purpur_squares", 1),
        ("phantom_purpur_lines", "blockus:phantom_purpur_lines", 1),
    ]

    written = ["src/main/generated/data/blockus/recipes/phantom_purpur_block.json",
               "src/main/generated/data/blockus/recipes/viridite.json"]
    for name, result, count in phantom_outputs:
        recipe_name = f"{name}_from_phantom_purpur_block_stonecutting"
        stonecut(recipe_name, base, result, count)
        written.append(f"src/main/generated/data/blockus/recipes/{recipe_name}.json")

    REPORT.write_text(
        "Blockus Viridite + Phantom Purpur recipe patch applied.\n\n"
        "Deleted old Phantom Purpur recipe files:\n"
        + "\n".join(f"- {p}" for p in deleted)
        + "\n\nWritten recipe files:\n"
        + "\n".join(f"- {p}" for p in written)
        + "\n\nNotes:\n"
        "- Viridite recipe: 8 deepslate + 1 green dye -> 8 blockus:viridite.\n"
        "- Phantom Purpur Block recipe: 8 purpur blocks + 1 phantom membrane -> 8 blockus:phantom_purpur_block.\n"
        "- Every Phantom Purpur derivative recipe generated here uses blockus:phantom_purpur_block as the stonecutter input.\n",
        encoding="utf-8"
    )
    print("Applied Blockus Viridite + Phantom Purpur recipe patch.")
    print(f"Deleted old Phantom Purpur recipes: {len(deleted)}")
    print(f"Wrote recipe files: {len(written)}")
    print(f"Report: {REPORT}")


if __name__ == "__main__":
    main()
