# Blockus restore stonecutter recipes patch

This patch restores stonecutting and core crafting recipes that may have been removed by the earlier stale-output cleanup pass before the audit became bundle-aware.

It does not delete lit redstone lamp state recipes and does not touch amethyst cleanup.

Run from the NocturneBlockus repo root:

```powershell
Expand-Archive .lockus_restore_stonecutter_recipes_patch.zip -DestinationPath . -Force
py .pply_blockus_restore_stonecutter_recipes.py
py .udit_blockus_bundle_aware_v2.py
.\gradlew.bat clean build
```
