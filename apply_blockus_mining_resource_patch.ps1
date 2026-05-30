# Blockus mining tag resource patch
# Run this from the root of your NocturneBlockus repository.

$ErrorActionPreference = "Stop"

function Copy-TagIfPresent($relativePath) {
    $src = Join-Path "src/main/generated/data/minecraft/tags/blocks" $relativePath
    $dst = Join-Path "src/main/resources/data/minecraft/tags/blocks" $relativePath

    if (Test-Path $src) {
        New-Item -ItemType Directory -Force -Path (Split-Path $dst) | Out-Null
        Copy-Item $src $dst -Force
        Write-Host "Copied $relativePath to src/main/resources"
    }
    else {
        Write-Warning "Missing source tag: $src"
    }
}

# Keep only the runtime-critical vanilla/minecraft tags as hand-maintained resources.
$tagFiles = @(
    "mineable/pickaxe.json",
    "mineable/axe.json",
    "mineable/shovel.json",
    "mineable/hoe.json",
    "needs_stone_tool.json",
    "needs_iron_tool.json",
    "needs_diamond_tool.json",
    "walls.json"
)

foreach ($file in $tagFiles) {
    Copy-TagIfPresent $file
}

# Remove the old generated minecraft tag forest, including both outdated singular tags/block
# and generated plural tags/blocks. This prevents stale full-Blockus tags from being packed.
$generatedMinecraftTags = "src/main/generated/data/minecraft/tags"
if (Test-Path $generatedMinecraftTags) {
    Remove-Item $generatedMinecraftTags -Recurse -Force
    Write-Host "Removed $generatedMinecraftTags"
}
else {
    Write-Host "No generated minecraft tags folder found. Nothing to remove there."
}

Write-Host "Patch applied. Next: run .\\gradlew.bat clean build, then inspect the jar contents."
