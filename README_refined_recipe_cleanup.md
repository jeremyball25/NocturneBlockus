# Refined Blockus recipe cleanup toolkit

This version uses your uploaded audit reports to avoid the unsafe “delete every invalid recipe” approach.

## Run order

From the repo root:

```powershell
git switch -c polish/refined-recipe-cleanup
py .\audit_blockus.py
py .\cleanup_blockus_recipes_refined.py
```

Inspect:

```text
audit_reports/refined_recipe_cleanup_plan.csv
audit_reports/manual_recipe_repairs.csv
```

Then apply the safe cleanup:

```powershell
py .\cleanup_blockus_recipes_refined.py --apply-safe
py .\audit_blockus.py
```

## What safe mode deletes

Safe mode deletes recipe files in these categories:

1. `delete_stale_output`: recipes whose `blockus:*` result is not registered.
2. `delete_invalid_vanilla_output`: recipes that output vanilla items but depend on removed Blockus blocks.
3. `delete_invalid_has_clean_alternative`: broken duplicate recipes where the output still has at least one clean recipe.

## What safe mode does not delete

It leaves `manual_repair_live_output` recipes untouched. These output included Blockus blocks, but their only recipes reference removed ingredients. In your uploaded reports, this mostly affects:

- bluestone decorative variants
- viridite decorative variants
- a few buttons/pressure plates
- `blaze_pillar`
- `snow_pillar`
- `copper_jack_o_lantern`

Those need a design decision: add fallback recipes, re-add the missing base blocks, or intentionally leave them creative-only.

## Strict mode

```powershell
py .\cleanup_blockus_recipes_refined.py --apply-strict
```

Strict mode deletes even the manual-repair recipes. Only use it if you are okay with those included blocks becoming recipe-less until you add new recipes.
