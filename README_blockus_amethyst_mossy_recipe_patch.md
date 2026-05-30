# Blockus Amethyst + Mossy Recipe Patch

Run from the NocturneBlockus repo root:

```powershell
Expand-Archive .\blockus_amethyst_mossy_recipe_patch.zip -DestinationPath . -Force
py .\apply_blockus_amethyst_mossy_recipe_patch.py
py .\audit_blockus_bundle_aware_v2.py
.\gradlew.bat clean build
```

What it does:
- Adds missing Amethyst blocks to the Blockus Trimmed creative tab.
- Rewrites sturdy_deepslate.json cleanly.
- Adds/repairs recipes for:
  - mossy_tuff_bricks
  - mossy_tuff_bricks_slab
  - mossy_tuff_bricks_stairs
  - mossy_tuff_brick_wall
  - stonecutting variants
- Does not delete or edit lit redstone lamp state blocks/recipes.
