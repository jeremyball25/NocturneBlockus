# Blockus final validation toolkit

Copy `final_validate_blockus.py` into the root of your NocturneBlockus repo.

Recommended run after building:

```powershell
.\gradlew.bat clean build
py .\final_validate_blockus.py --expect-no-amethyst
```

Optional:

```powershell
py .\final_validate_blockus.py --expect-no-amethyst --run-audit
```

It writes reports to:

```text
final_validation_reports/
```

The script checks:
- Core project layout
- Generated resources inclusion
- Correct plural Minecraft mining tags
- Absence of stale singular `tags/block` mining tag paths
- Key recipes for viridite, phantom purpur, mossy tuff, tuff, deepslate, obsidian, and ice
- Phantom Purpur derivative inputs
- Optional amethyst removal
- Existing audit report row counts
- Built JAR contents
- Git working tree cleanliness
