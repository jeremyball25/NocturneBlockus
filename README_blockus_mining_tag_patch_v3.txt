Blockus mining tag patch v3

What this does:
- Replaces the v2 broad mining tags with a narrow mining patch based on the original Blockus mineable/pickaxe intent.
- Adds the current missing entries that caused the original patch to be incomplete: sturdy_deepslate and the current stone pressure plates.
- Keeps ice_brick_wall in pickaxe mining so the new ice wall behaves with the rest of the ice brick family.
- Removes lamp/lantern blocks from mineable/pickaxe. Lanterns are made faster by lowering their block strength in BlockusBlocks.java instead.
- Removes paper-family blocks from mineable/axe.
- Writes both tags/blocks and tags/block copies, so applying this after v1/v2 overwrites the old broad/stale patch files. Minecraft 1.20.1 uses tags/blocks.

Counts:
- mineable/pickaxe: 189
- mineable/axe: 3
- needs_iron_tool: 1
- needs_diamond_tool: 14

Apply from the project root:
Expand-Archive .\blockus_mining_tag_patch_v3.zip -DestinationPath . -Force
.\gradlew.bat clean build
