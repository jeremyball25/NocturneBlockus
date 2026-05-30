$ErrorActionPreference = "Stop"
$root = Get-Location
$patchRoot = Join-Path $root "patch_files"

if (-not (Test-Path (Join-Path $root "build.gradle"))) {
    throw "Run this script from the NocturneBlockus project root."
}

Copy-Item -Recurse -Force (Join-Path $patchRoot "src") $root
Write-Host "Applied user-notes recipe patch: bluestone, polished_netherrack, blaze_bricks. audit_external_allowed_ids.txt is already extracted in the repo root."
Write-Host "Note: minecraft:copper_torch is intentionally left as a modpack/backport dependency."
Write-Host "Next: py .\audit_blockus.py, then review invalid_recipe_references.csv knowing copper_torch is an intentional external ID."
