from pathlib import Path

root = Path.cwd()
path = root / "src/main/java/com/brand/blockus/utils/helper/BlockFactory.java"
if not path.exists():
    raise SystemExit(f"Could not find {path}")

text = path.read_text(encoding="utf-8")
original = text

# Remove explicit imports for the deleted amethyst block subclasses.
for imp in [
    "import com.brand.blockus.blocks.base.amethyst.AmethystSlabBlock;",
    "import com.brand.blockus.blocks.base.amethyst.AmethystStairsBlock;",
    "import com.brand.blockus.blocks.base.amethyst.AmethystWallBlock;",
]:
    text = text.replace(imp + "\n", "")
    text = text.replace(imp + " ", "")  # handles compact one-line source formatting

# Handle both normal pretty formatting and the compact one-line formatting in this repo.
replacements = {
    # Slab: remove amethyst special case and let non-redstone blocks use vanilla SlabBlock.
    "if (BlockChecker.isAmethyst(baseId)) { return copy(base).factory(AmethystSlabBlock::new).register(slabId); } else if (BlockChecker.isRedstone(baseId))":
        "if (BlockChecker.isRedstone(baseId))",
    "if (BlockChecker.isAmethyst(baseId)) {\n            return copy(base).factory(AmethystSlabBlock::new).register(slabId);\n        } else if (BlockChecker.isRedstone(baseId))":
        "if (BlockChecker.isRedstone(baseId))",

    # Stairs: remove amethyst special case and let non-redstone blocks use vanilla StairBlock.
    "if (BlockChecker.isAmethyst(baseId)) { return copy(base).factory(properties -> new AmethystStairsBlock(base.defaultBlockState(), properties)).register(stairsId); } else if (BlockChecker.isRedstone(baseId))":
        "if (BlockChecker.isRedstone(baseId))",
    "if (BlockChecker.isAmethyst(baseId)) {\n            return copy(base).factory(properties -> new AmethystStairsBlock(base.defaultBlockState(), properties)).register(stairsId);\n        } else if (BlockChecker.isRedstone(baseId))":
        "if (BlockChecker.isRedstone(baseId))",

    # Wall: remove amethyst special case and let non-redstone blocks use vanilla WallBlock.
    "if (BlockChecker.isAmethyst(baseId)) { return copy(base).factory(AmethystWallBlock::new).register(wallId); } else if (BlockChecker.isRedstone(baseId))":
        "if (BlockChecker.isRedstone(baseId))",
    "if (BlockChecker.isAmethyst(baseId)) {\n            return copy(base).factory(AmethystWallBlock::new).register(wallId);\n        } else if (BlockChecker.isRedstone(baseId))":
        "if (BlockChecker.isRedstone(baseId))",
}

for old, new in replacements.items():
    text = text.replace(old, new)

bad_refs = ["AmethystSlabBlock", "AmethystStairsBlock", "AmethystWallBlock"]
remaining = [ref for ref in bad_refs if ref in text]
if remaining:
    raise SystemExit("BlockFactory.java still contains references to: " + ", ".join(remaining))

if text == original:
    print("No changes made. BlockFactory.java may already be cleaned.")
else:
    path.write_text(text, encoding="utf-8")
    print("Cleaned amethyst subclass references from BlockFactory.java")
