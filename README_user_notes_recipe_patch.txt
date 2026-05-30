Blockus user-notes recipe patch

This patch is intentionally small and does NOT run the previous broad remaining-recipe repair script.
It applies the design notes:

1. Keep minecraft:copper_torch as intentional because the modpack has a copper torch backport.
2. Add polished_netherrack: 4 netherrack -> 4 polished_netherrack.
3. Do not replace snow_pillar, viridite, or polished_sculk paths; keep normal/stonecutter routes.
4. Leave blaze_pillar alone and add the missing blaze_bricks entry recipe.
5. Add bluestone entry recipe: 8 stone + 1 lapis lazuli -> 8 bluestone.

Apply:
  Expand-Archive .\blockus_user_notes_recipe_patch.zip -DestinationPath . -Force
  Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass -Force
  .\apply_blockus_user_notes_recipe_patch.ps1

Then:
  py .\audit_blockus.py
  py .\filter_invalid_recipes_modpack_aware.py

Review:
  audit_reports\invalid_recipe_references.csv
  audit_reports\invalid_recipe_references_modpack_aware.csv

If you already ran repair_remaining_blockus_recipes.py from the older toolkit, revert that commit or restore the affected recipe files before applying this patch.
