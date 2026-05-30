#!/usr/bin/env python3
"""Filter audit invalid recipe references using audit_external_allowed_ids.txt.
Run after py .\audit_blockus.py.
Outputs audit_reports/invalid_recipe_references_modpack_aware.csv
"""
from pathlib import Path
import csv
root=Path.cwd()
allow_file=root/'audit_external_allowed_ids.txt'
report=root/'audit_reports'/'invalid_recipe_references.csv'
out=root/'audit_reports'/'invalid_recipe_references_modpack_aware.csv'
allowed=set()
if allow_file.exists():
    for line in allow_file.read_text(encoding='utf-8').splitlines():
        line=line.strip()
        if line and not line.startswith('#'):
            allowed.add(line)
rows=[]
if report.exists():
    with report.open(newline='', encoding='utf-8') as f:
        r=csv.DictReader(f)
        fieldnames=r.fieldnames or ['recipe','id','problem']
        for row in r:
            if row.get('id','').strip() not in allowed:
                rows.append(row)
else:
    raise SystemExit('Missing audit_reports/invalid_recipe_references.csv. Run audit_blockus.py first.')
out.parent.mkdir(exist_ok=True)
with out.open('w', newline='', encoding='utf-8') as f:
    w=csv.DictWriter(f, fieldnames=fieldnames)
    w.writeheader(); w.writerows(rows)
print(f'Allowed external IDs: {len(allowed)}')
print(f'Filtered invalid recipe rows: {len(rows)}')
print(f'Wrote: {out}')
