$ErrorActionPreference = "Stop"
$root = Get-Location

Write-Host "Applying recipe design patch:"
Write-Host "- bluestone: stone + lapis -> 8"
Write-Host "- blaze_bricks: nether brick blocks + blaze powder -> 8"
Write-Host "- polished_netherrack: 4 netherrack -> 4"
Write-Host "- copper_torch is preserved as an external mod/backport ID"

Copy-Item -Recurse -Force (Join-Path $root "patch_files\src") $root

Write-Host ""
Write-Host "Done. Recommended next commands:"
Write-Host "  py .\audit_blockus_bundle_aware.py"
Write-Host "  .\gradlew.bat clean build"
