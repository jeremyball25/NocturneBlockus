Blockus Final Audit Toolkit
===========================

Run from the root of your NocturneBlockus repo:

    python audit_blockus.py

It does not modify files. It writes reports to:

    audit_reports/

Main reports:
- missing_loot_tables.csv
- missing_expected_pickaxe_tags.csv
- invalid_tool_tag_references.csv
- invalid_recipe_references.csv
- stale_recipe_outputs.csv
- registered_blocks_without_recipe_outputs.csv
- bloat_candidates.csv
- summary.txt

The script parses BlockusBlocks.java, expands BSSWBundle families, and checks data files in src/main/generated and src/main/resources.
Treat recipe/no-recipe findings as a checklist. Some blocks, especially lit state variants, may intentionally have no recipe.
