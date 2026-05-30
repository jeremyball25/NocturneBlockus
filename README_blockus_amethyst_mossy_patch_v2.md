# Blockus Amethyst + Mossy Tuff patch v2

This patch fixes two very specific issues:

1. Adds the missing Amethyst family entries to `BuildingBlocksGroup.java`:
   - `POLISHED_AMETHYST`
   - `AMETHYST_BRICKS`
   - `CHISELED_AMETHYST`
   - `AMETHYST_PILLAR`
   - `AMETHYST_LANTERN`
   - `AMETHYST_LANTERN_BLOCK`
   - `AMETHYST_LAMP`

2. Adds Mossy Tuff Brick variant recipes using the correct registered singular IDs:
   - `blockus:mossy_tuff_brick_slab`
   - `blockus:mossy_tuff_brick_stairs`
   - `blockus:mossy_tuff_brick_wall`

Run from the repo root:

```powershell
Expand-Archive .lockus_amethyst_mossy_patch_v2.zip -DestinationPath . -Force
py .pply_blockus_amethyst_mossy_patch_v2.py
py .udit_blockus_bundle_aware_v2.py
.\gradlew.bat clean build
```
