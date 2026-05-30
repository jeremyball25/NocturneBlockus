Blockus mining resource patch
=============================

Run apply_blockus_mining_resource_patch.ps1 from the root of your NocturneBlockus repo.

What it does:
1. Copies the curated minecraft runtime tags from:
   src/main/generated/data/minecraft/tags/blocks/
   into:
   src/main/resources/data/minecraft/tags/blocks/

2. Deletes the old generated minecraft tag folder:
   src/main/generated/data/minecraft/tags/

This keeps recipe/loot/model files in src/main/generated, but stops the jar from shipping a big stale minecraft tag layer.

After applying:
  .\\gradlew.bat clean build

Then check:
  $jar = Get-ChildItem .\\build\\libs\\blockus-*.jar | Where-Object { $_.Name -notmatch "sources|dev" } | Select-Object -First 1
  jar tf $jar.FullName | Select-String "data/minecraft/tags/blocks/mineable/pickaxe.json"
  jar tf $jar.FullName | Select-String "data/minecraft/tags/block/mineable/pickaxe.json"

The first command should show the plural path.
The second command should show nothing.
