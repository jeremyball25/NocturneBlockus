Blockus remove-amethyst + mossy tuff stonecutter patch

Run from the NocturneBlockus repo root:

  git switch -c polish/remove-amethyst-mossy-stonecutter
  Expand-Archive .\blockus_remove_amethyst_mossy_stonecutter_patch.zip -DestinationPath . -Force
  py .\apply_blockus_remove_amethyst_add_mossy_stonecutter.py
  py .\audit_blockus_bundle_aware_v2.py
  .\gradlew.bat clean build

What it does:
- Removes amethyst Blockus block registrations from BlockusBlocks.java.
- Removes any amethyst entries from BuildingBlocksGroup.java.
- Deletes Blockus amethyst assets/data files under src/main/generated and src/main/resources.
- Prunes blockus:*amethyst* values from remaining JSON tag/lang files.
- Adds stonecutting recipes:
  blockus:mossy_tuff_bricks -> blockus:mossy_tuff_brick_slab x2
  blockus:mossy_tuff_bricks -> blockus:mossy_tuff_brick_stairs x1
- Deletes wrong plural mossy_tuff_bricks_slab/stairs recipe files from older patches if present.
