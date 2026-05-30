Blockus bundle-aware recipe audit + recipe design patch

Why this exists:
The previous audit script undercounted registered blocks because it did not expand BSSWBundle entries.
That made legitimate blocks like blockus:bluestone, blockus:blaze_bricks,
blockus:polished_netherrack, blockus:viridite, blockus:snow_bricks, and their variants
look stale/unregistered.

Included:
- audit_blockus_bundle_aware.py
- audit_external_allowed_ids.txt
- patch_files/src/main/generated/data/blockus/recipes/bluestone.json
- patch_files/src/main/generated/data/blockus/recipes/blaze_bricks.json
- patch_files/src/main/generated/data/blockus/recipes/polished_netherrack.json
- apply_blockus_recipe_design_patch.ps1

Usage:
1. Expand this zip into the repo root.
2. Run:
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass -Force
   .\apply_blockus_recipe_design_patch.ps1
   py .\audit_blockus_bundle_aware.py
   .\gradlew.bat clean build

The bundle-aware reports are written to audit_reports/ and should be used instead of
the older CSVs for recipe/tag decisions.
