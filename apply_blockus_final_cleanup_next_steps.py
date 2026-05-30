
from pathlib import Path
import json
import re
import shutil

ROOT = Path.cwd()

AMETHYST_FIELD_NAMES = {
    "POLISHED_AMETHYST",
    "AMETHYST_BRICKS",
    "CHISELED_AMETHYST",
    "AMETHYST_PILLAR",
    "AMETHYST_LANTERN",
    "AMETHYST_LANTERN_BLOCK",
    "AMETHYST_LAMP",
}

AMETHYST_ID_FRAGMENTS = [
    "polished_amethyst",
    "amethyst_brick",
    "amethyst_bricks",
    "chiseled_amethyst",
    "amethyst_pillar",
    "amethyst_lantern",
    "amethyst_lantern_block",
    "amethyst_lamp",
]

def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")

def write_text(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8", newline="\n")

def remove_java_static_statements(text: str) -> str:
    # Remove import lines for deleted amethyst block classes.
    text = re.sub(r'^\s*import\s+com\.brand\.blockus\.blocks\.base\.amethyst\.[^;]+;\s*\n', '', text, flags=re.MULTILINE)

    # Remove any static field statement that declares one of the amethyst fields.
    for name in AMETHYST_FIELD_NAMES:
        pattern = re.compile(
            r'\n\s*public\s+static\s+final\s+[^;\n]*\b' + re.escape(name) + r'\b\s*=\s*.*?;\s*',
            flags=re.DOTALL
        )
        text = pattern.sub('\n', text)

    # Remove any remaining lines in registries/item groups that reference the field names.
    lines = []
    for line in text.splitlines():
        if any(name in line for name in AMETHYST_FIELD_NAMES):
            continue
        lines.append(line)
    text = "\n".join(lines) + "\n"

    # Clean up excessive blank lines.
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text

def prune_json_value(value):
    """Remove blockus:*amethyst* values from tags/list-like JSON while preserving other content."""
    if isinstance(value, list):
        new_items = []
        changed = False
        for item in value:
            keep = True
            if isinstance(item, str):
                if item.startswith("blockus:") and "amethyst" in item:
                    keep = False
            elif isinstance(item, dict):
                item_id = item.get("id")
                if isinstance(item_id, str) and item_id.startswith("blockus:") and "amethyst" in item_id:
                    keep = False
                else:
                    pruned, inner_changed = prune_json_value(item)
                    item = pruned
                    changed = changed or inner_changed
            else:
                pruned, inner_changed = prune_json_value(item)
                item = pruned
                changed = changed or inner_changed
            if keep:
                new_items.append(item)
            else:
                changed = True
        return new_items, changed

    if isinstance(value, dict):
        new_dict = {}
        changed = False
        for k, v in value.items():
            # Remove blockus amethyst lang keys and advancement criteria keys if present.
            if isinstance(k, str) and "amethyst" in k and ("blockus." in k or k.startswith("has_") or k.startswith("inventory_changed")):
                changed = True
                continue
            pruned, inner_changed = prune_json_value(v)
            new_dict[k] = pruned
            changed = changed or inner_changed
        return new_dict, changed

    return value, False

def delete_path(path: Path, deleted: list[str]) -> None:
    if path.exists():
        if path.is_dir():
            shutil.rmtree(path)
        else:
            path.unlink()
        deleted.append(str(path.relative_to(ROOT)))

def main():
    deleted = []
    modified = []

    # 1. Delete amethyst Java implementation classes.
    delete_path(ROOT / "src/main/java/com/brand/blockus/blocks/base/amethyst", deleted)

    # 2. Remove amethyst field imports/registrations/usages from key Java files.
    java_targets = [
        ROOT / "src/main/java/com/brand/blockus/registry/content/BlockusBlocks.java",
        ROOT / "src/main/java/com/brand/blockus/itemgroups/content/BuildingBlocksGroup.java",
    ]
    # Also scan all Java files for straggler references to the deleted fields.
    java_targets.extend((ROOT / "src/main/java").rglob("*.java"))
    seen = set()
    for path in java_targets:
        if not path.exists() or path in seen:
            continue
        seen.add(path)
        text = read_text(path)
        new_text = remove_java_static_statements(text)
        if new_text != text:
            write_text(path, new_text)
            modified.append(str(path.relative_to(ROOT)))

    # 3. Delete generated/resource asset/data files whose filename/path is an amethyst Blockus asset.
    search_roots = [
        ROOT / "src/main/generated",
        ROOT / "src/main/resources",
    ]
    for search_root in search_roots:
        if not search_root.exists():
            continue
        # Delete files with amethyst in path or filename.
        for path in sorted(search_root.rglob("*"), reverse=True):
            if path.exists() and path.is_file():
                rel = str(path.relative_to(ROOT)).replace("\\", "/")
                if "/blockus/" in rel and "amethyst" in rel:
                    delete_path(path, deleted)

        # Remove empty directories after deletes.
        for path in sorted(search_root.rglob("*"), reverse=True):
            if path.is_dir():
                try:
                    path.rmdir()
                except OSError:
                    pass

    # 4. Prune blockus amethyst references from remaining JSON files (tags/lang/etc.).
    for search_root in search_roots:
        if not search_root.exists():
            continue
        for path in search_root.rglob("*.json"):
            try:
                text = read_text(path)
                if "blockus:" not in text and "amethyst" not in text:
                    continue
                data = json.loads(text)
            except Exception:
                continue
            pruned, changed = prune_json_value(data)
            if changed:
                write_text(path, json.dumps(pruned, indent=2, ensure_ascii=False) + "\n")
                modified.append(str(path.relative_to(ROOT)))

    # 5. Delete old audit reports so validators don't read stale CSVs.
    audit_dir = ROOT / "audit_reports"
    if audit_dir.exists():
        delete_path(audit_dir, deleted)

    # Report straggler amethyst references.
    stragglers = []
    for path in (ROOT / "src/main").rglob("*"):
        if not path.is_file():
            continue
        try:
            text = read_text(path)
        except Exception:
            continue
        if "blockus:" in text and "amethyst" in text:
            stragglers.append(str(path.relative_to(ROOT)))

    report = ROOT / "final_cleanup_next_steps_report.txt"
    report.write_text(
        "Final cleanup next-steps report\n"
        "===============================\n\n"
        f"Deleted paths/files: {len(deleted)}\n"
        + "\n".join(f"  D {p}" for p in deleted[:300])
        + ("\n  ...\n" if len(deleted) > 300 else "\n")
        + f"\nModified files: {len(modified)}\n"
        + "\n".join(f"  M {p}" for p in sorted(set(modified))[:300])
        + ("\n  ...\n" if len(set(modified)) > 300 else "\n")
        + f"\nRemaining src/main files containing both 'blockus:' and 'amethyst': {len(stragglers)}\n"
        + "\n".join(f"  ? {p}" for p in stragglers[:300])
        + ("\n  ...\n" if len(stragglers) > 300 else "\n"),
        encoding="utf-8",
    )

    print(f"Deleted {len(deleted)} paths/files and modified {len(set(modified))} files.")
    print("Deleted audit_reports/ so old CSV failures do not linger.")
    print("Wrote final_cleanup_next_steps_report.txt.")
    if stragglers:
        print(f"WARNING: {len(stragglers)} possible amethyst references remain. Review the report.")
    else:
        print("No remaining src/main files containing both 'blockus:' and 'amethyst' were found.")

if __name__ == "__main__":
    main()
