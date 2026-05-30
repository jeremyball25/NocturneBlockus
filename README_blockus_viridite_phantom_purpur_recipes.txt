Blockus Viridite + Phantom Purpur recipe patch

Apply from the NocturneBlockus repo root:

  git switch -c polish/viridite-phantom-purpur-recipes
  Expand-Archive .\blockus_viridite_phantom_purpur_recipes_patch.zip -DestinationPath . -Force
  py .\apply_blockus_viridite_phantom_purpur_recipes.py
  py .\audit_blockus_bundle_aware_v2.py
  .\gradlew.bat clean build

This patch:
- Adds a base Viridite crafting recipe.
- Rewrites Phantom Purpur Block as purpur blocks around a phantom membrane.
- Deletes existing phantom_purpur recipe files.
- Recreates every Phantom Purpur derivative as a stonecutting recipe from blockus:phantom_purpur_block.
