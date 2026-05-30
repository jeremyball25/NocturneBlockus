from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path.cwd()

AMETHYST_BLOCKUS_RE = re.compile(r'blockus:[a-z0-9_/.-]*amethyst[a-z0-9_/.-]*')


def read_text(path: Path) -> str:
    return path.read_text(encoding='utf-8-sig')


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding='utf-8', newline='\n')


def remove_line_containing(text: str, needles: list[str]) -> str:
    out = []
    for line in text.splitlines():
        if any(n in line for n in needles):
            continue
        out.append(line.rstrip())
    return '\n'.join(out) + ('\n' if out else '')


def remove_blockusblocks_amethyst() -> list[str]:
    path = ROOT / 'src/main/java/com/brand/blockus/registry/content/BlockusBlocks.java'
    changed = []
    if not path.exists():
        return [f'MISSING {path}']
    text = read_text(path)
    original = text

    # Remove explicit amethyst-only imports.
    text = text.replace('import com.brand.blockus.blocks.base.amethyst.AmethystLampBlock; ', '')
    text = text.replace('import com.brand.blockus.blocks.base.amethyst.AmethystPillarBlock; ', '')
    text = text.replace('import com.brand.blockus.blocks.base.amethyst.AmethystLampBlock;\n', '')
    text = text.replace('import com.brand.blockus.blocks.base.amethyst.AmethystPillarBlock;\n', '')

    # Source is often minified onto one line in this slim repo. Remove static declarations by identifier.
    ids = [
        'POLISHED_AMETHYST',
        'AMETHYST_BRICKS',
        'CHISELED_AMETHYST',
        'AMETHYST_PILLAR',
        'AMETHYST_LANTERN_BLOCK',
        'AMETHYST_LANTERN',
        'AMETHYST_LAMP',
    ]
    for ident in ids:
        # Remove complete Java field declaration containing this identifier.
        # The declaration starts at public static final and ends at the next semicolon.
        new_text = re.sub(r'\s*public\s+static\s+final\s+[^;]*\b' + re.escape(ident) + r'\b[^;]*;', '', text)
        if new_text != text:
            changed.append(f'removed BlockusBlocks field {ident}')
            text = new_text

    # Remove orphan comment if left behind.
    text = re.sub(r'\s*// Amethyst\s*(?=//|public static final|})', ' ', text)

    if text != original:
        write_text(path, text)
    return changed or ['no BlockusBlocks amethyst declarations found to remove']


def remove_itemgroup_amethyst() -> list[str]:
    path = ROOT / 'src/main/java/com/brand/blockus/itemgroups/content/BuildingBlocksGroup.java'
    if not path.exists():
        return [f'MISSING {path}']
    text = read_text(path)
    original = text
    # Remove any line added by previous patches and any standalone Amethyst comment.
    text = remove_line_containing(text, ['AMETHYST', '// Amethyst'])
    if text != original:
        write_text(path, text)
        return ['removed amethyst entries from BuildingBlocksGroup']
    return ['no BuildingBlocksGroup amethyst entries found']


def prune_json_amethyst(obj):
    """Remove blockus:*amethyst* references from tag-like JSON structures and lang keys."""
    changed = False
    if isinstance(obj, list):
        new = []
        for item in obj:
            keep = True
            if isinstance(item, str) and AMETHYST_BLOCKUS_RE.search(item):
                keep = False
            elif isinstance(item, dict):
                item2, ch = prune_json_amethyst(item)
                changed |= ch
                # Remove tag optional object if its id is blockus:*amethyst*
                if isinstance(item2, dict) and isinstance(item2.get('id'), str) and AMETHYST_BLOCKUS_RE.search(item2['id']):
                    keep = False
                else:
                    item = item2
            if keep:
                new.append(item)
            else:
                changed = True
        return new, changed
    if isinstance(obj, dict):
        new = {}
        for k, v in obj.items():
            # Lang files: remove amethyst translation keys/values.
            if isinstance(k, str) and 'amethyst' in k.lower() and 'blockus' in k.lower():
                changed = True
                continue
            if isinstance(v, str) and AMETHYST_BLOCKUS_RE.search(v):
                changed = True
                continue
            v2, ch = prune_json_amethyst(v)
            changed |= ch
            new[k] = v2
        return new, changed
    return obj, False


def delete_amethyst_resource_files() -> list[str]:
    roots = [ROOT / 'src/main/generated', ROOT / 'src/main/resources']
    deleted = []
    for root in roots:
        if not root.exists():
            continue
        for path in sorted(root.rglob('*')):
            if path.is_file() and 'amethyst' in str(path).lower():
                path.unlink()
                deleted.append(str(path.relative_to(ROOT)))
    return deleted


def prune_amethyst_refs_in_json() -> list[str]:
    roots = [ROOT / 'src/main/generated', ROOT / 'src/main/resources']
    changed_files = []
    for root in roots:
        if not root.exists():
            continue
        for path in root.rglob('*.json'):
            # Recipes or resources with amethyst in filename are deleted elsewhere.
            if 'amethyst' in str(path).lower():
                continue
            try:
                obj = json.loads(read_text(path))
            except Exception:
                continue
            obj2, changed = prune_json_amethyst(obj)
            if changed:
                write_text(path, json.dumps(obj2, indent=2, ensure_ascii=False) + '\n')
                changed_files.append(str(path.relative_to(ROOT)))
    return changed_files


def write_mossy_tuff_stonecutter_recipes() -> list[str]:
    recipe_dir = ROOT / 'src/main/generated/data/blockus/recipes'
    recipe_dir.mkdir(parents=True, exist_ok=True)
    recipes = {
        'mossy_tuff_brick_slab_from_mossy_tuff_bricks_stonecutting.json': {
            'type': 'minecraft:stonecutting',
            'ingredient': {'item': 'blockus:mossy_tuff_bricks'},
            'result': 'blockus:mossy_tuff_brick_slab',
            'count': 2,
        },
        'mossy_tuff_brick_stairs_from_mossy_tuff_bricks_stonecutting.json': {
            'type': 'minecraft:stonecutting',
            'ingredient': {'item': 'blockus:mossy_tuff_bricks'},
            'result': 'blockus:mossy_tuff_brick_stairs',
            'count': 1,
        },
    }
    written = []
    for name, data in recipes.items():
        path = recipe_dir / name
        write_text(path, json.dumps(data, indent=2) + '\n')
        written.append(str(path.relative_to(ROOT)))

    # Remove wrong plural variants from earlier patches, if present.
    wrong_names = [
        'mossy_tuff_bricks_slab.json',
        'mossy_tuff_bricks_stairs.json',
        'mossy_tuff_bricks_wall.json',
        'mossy_tuff_bricks_slab_from_mossy_tuff_bricks_stonecutting.json',
        'mossy_tuff_bricks_stairs_from_mossy_tuff_bricks_stonecutting.json',
        'mossy_tuff_bricks_wall_from_mossy_tuff_bricks_stonecutting.json',
    ]
    for name in wrong_names:
        path = recipe_dir / name
        if path.exists():
            path.unlink()
            written.append('deleted wrong-id recipe ' + str(path.relative_to(ROOT)))
    return written


def main() -> None:
    print('Applying Blockus patch: remove amethyst family and add mossy tuff slab/stair stonecutting recipes')
    actions = []
    actions.extend(remove_blockusblocks_amethyst())
    actions.extend(remove_itemgroup_amethyst())
    deleted = delete_amethyst_resource_files()
    actions.append(f'deleted {len(deleted)} amethyst resource/data files')
    pruned = prune_amethyst_refs_in_json()
    actions.append(f'pruned amethyst references from {len(pruned)} JSON files')
    actions.extend(write_mossy_tuff_stonecutter_recipes())

    report = ROOT / 'blockus_remove_amethyst_patch_report.txt'
    write_text(report, '\n'.join(actions) + '\n\nDeleted amethyst files:\n' + '\n'.join(deleted) + '\n\nPruned JSON files:\n' + '\n'.join(pruned) + '\n')
    for line in actions:
        print('- ' + line)
    print(f'Wrote report: {report}')
    print('Next: run audit/build, then test /give blockus:amethyst_lamp should fail, and JEI should show mossy tuff slab/stair stonecutting recipes.')


if __name__ == '__main__':
    main()
