
# Blockus final cleanup next steps

This patch addresses the validator result where amethyst Java classes still remain in the source/JAR even after the generated amethyst assets were deleted.

Run from the repo root:

```powershell
git switch -c polish/final-cleanup-next-steps
Expand-Archive .\blockus_final_cleanup_next_steps_patch.zip -DestinationPath . -Force
py .\apply_blockus_final_cleanup_next_steps.py
.\gradlew.bat clean build
py .\audit_blockus_bundle_aware_v2.py
py .\final_validate_blockus.py --expect-no-amethyst
```

If the validator still reports stale audit CSVs, delete `audit_reports/` and rerun the current audit script before validation:

```powershell
Remove-Item -Recurse -Force .\audit_reports -ErrorAction SilentlyContinue
py .\audit_blockus_bundle_aware_v2.py
py .\final_validate_blockus.py --expect-no-amethyst
```

Review the generated `final_cleanup_next_steps_report.txt` before committing.
