import csv
import json
import re
from pathlib import Path
from typing import Any, Iterable

ROOT = Path.cwd()
JAVA = ROOT / "src/main/java/com/brand/blockus/registry/content/BlockusBlocks.java"
REPORTS = ROOT / "audit_reports"
REPORTS.mkdir(exist_ok=True)

DYE_COLORS = [
    "white", "orange", "magenta", "light_blue", "yellow", "lime", "pink", "gray",
    "light_gray", "cyan", "purple", "blue", "brown", "green", "red", "black"
]

# Vanilla 1.20.1-ish known-missing IDs that commonly slip in from newer versions.
KNOWN_MISSING_VANILLA = {
    "minecraft:tuff_bricks",
    "minecraft:polished_tuff",
    "minecraft:copper_torch",
}

def read_text(path: Path) -> str:
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8-sig", errors="replace")

def snake_constant(name: str) -> str:
    return name.lower()

def iter_java_statements(text: str):
    buf = []
    depth = 0
    in_str = False
    esc = False
    for ch in text:
        buf.append(ch)
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
        else:
            if ch == '"':
                in_str = True
            elif ch in "({[":
                depth += 1
            elif ch in ")}]":
                depth = max(0, depth - 1)
            elif ch == ";" and depth == 0:
                yield "".join(buf).strip()
                buf = []
    if buf:
        yield "".join(buf).strip()

def parse_registered_blocks() -> set[str]:
    text = read_text(JAVA)
    registered: set[str] = set()

    # BSSWBundle.of("foo"...).register() creates base, slab, stairs, and usually wall.
    for stmt in iter_java_statements(text):
        m = re.search(r'BSSWBundle\.of\("([^"]+)"', stmt)
        if m:
            base = m.group(1)
            registered.add(base)
            registered.add(f"{base}_slab")
            registered.add(f"{base}_stairs")
            if ".includeWall(false)" not in stmt:
                registered.add(f"{base}_wall")

        # StainedBlockBundle.of("redstone_lamp"...)
        m = re.search(r'StainedBlockBundle\.of\("([^"]+)"', stmt)
        if m:
            base = m.group(1)
            for color in DYE_COLORS:
                registered.add(f"{color}_{base}")

        # Explicit register/helper calls with literal IDs.
        for func in [
            "registerCopy", "registerOf", "pistonProof", "stoneDoor", "stoneTrapdoor",
            "woodenDoor", "woodenTrapdoor", "woodenPane", "redstoneLamp", "litRedstoneLamp",
            "lampBlock", "registerNetherStarBlock"
        ]:
            for mm in re.finditer(rf'{func}\("([^"]+)"', stmt):
                registered.add(mm.group(1))

        # pillar("tuff", ...) -> tuff_pillar
        for mm in re.finditer(r'(?<!\w)pillar\("([^"]+)"', stmt):
            registered.add(f"{mm.group(1)}_pillar")

        # pillar2("bluestone_lines", ...) registers that exact ID.
        for mm in re.finditer(r'pillar2\("([^"]+)"', stmt):
            registered.add(mm.group(1))

        # Helpers where the field name is the registered name.
        field = re.search(r'public\s+static\s+final\s+Block\s+([A-Z0-9_]+)\s*=', stmt)
        if field and any(token in stmt for token in [
            "= wall(", "= pillar(BlockusBlocks", "= stonePressurePlate(", "= stoneButton("
        ]):
            registered.add(snake_constant(field.group(1)))

    return registered

def load_external_allowed() -> set[str]:
    p = ROOT / "audit_external_allowed_ids.txt"
    if not p.exists():
        return set()
    return {
        line.strip()
        for line in read_text(p).splitlines()
        if line.strip() and not line.strip().startswith("#")
    }

def json_files_under(*parts: str):
    root = ROOT.joinpath(*parts)
    if not root.exists():
        return []
    return sorted(root.rglob("*.json"))

def load_json(path: Path):
    try:
        return json.loads(read_text(path))
    except Exception as e:
        return {"__json_error__": str(e)}

def walk_ids(obj: Any):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in {"item", "id", "tag"} and isinstance(v, str) and ":" in v:
                yield v
            yield from walk_ids(v)
    elif isinstance(obj, list):
        for x in obj:
            yield from walk_ids(x)

def recipe_result_id(obj: Any):
    if not isinstance(obj, dict):
        return None
    result = obj.get("result")
    if isinstance(result, str):
        return result
    if isinstance(result, dict):
        return result.get("item")
    return None

def write_csv(path: Path, rows: list[dict], fields: list[str]):
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for row in rows:
            w.writerow({field: row.get(field, "") for field in fields})

def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT)).replace("\\", "/")
    except Exception:
        return str(path).replace("\\", "/")

def main():
    registered = parse_registered_blocks()
    external_allowed = load_external_allowed()

    # Registered blocks
    write_csv(
        REPORTS / "bundle_aware_registered_blocks.csv",
        [{"block": f"blockus:{b}"} for b in sorted(registered)],
        ["block"],
    )

    # Loot tables
    loot_dirs = [
        ROOT / "src/main/generated/data/blockus/loot_tables/blocks",
        ROOT / "src/main/resources/data/blockus/loot_tables/blocks",
    ]
    loot_names = set()
    for d in loot_dirs:
        if d.exists():
            loot_names.update(p.stem for p in d.glob("*.json"))

    missing_loot = []
    for b in sorted(registered):
        # Lit states and technical powered variants are often intentionally not normal drops.
        if b.endswith("_lit"):
            continue
        if b not in loot_names:
            missing_loot.append({"block": f"blockus:{b}", "problem": "no block loot table found"})
    write_csv(REPORTS / "bundle_aware_missing_loot_tables.csv", missing_loot, ["block", "problem"])

    # Recipes
    recipes = json_files_under("src/main/generated/data/blockus/recipes") + json_files_under("src/main/resources/data/blockus/recipes")
    stale_outputs = []
    invalid_refs = []
    recipe_outputs = set()

    for p in recipes:
        obj = load_json(p)
        if "__json_error__" in obj:
            invalid_refs.append({"recipe": rel(p), "id": "", "problem": f"JSON parse error: {obj['__json_error__']}"})
            continue

        result = recipe_result_id(obj)
        if result:
            recipe_outputs.add(result)
            if result.startswith("blockus:") and result.split(":", 1)[1] not in registered:
                stale_outputs.append({"recipe": rel(p), "result": result, "problem": "result is not a bundle-aware registered block"})

        for ident in sorted(set(walk_ids(obj))):
            if ident == result:
                continue
            if ident in external_allowed:
                continue
            if ident.startswith("blockus:"):
                name = ident.split(":", 1)[1]
                if name not in registered:
                    invalid_refs.append({"recipe": rel(p), "id": ident, "problem": "blockus ingredient/reference not bundle-aware registered"})
            elif ident in KNOWN_MISSING_VANILLA:
                invalid_refs.append({"recipe": rel(p), "id": ident, "problem": "known non-vanilla 1.20.1 ID unless provided by another mod"})

    write_csv(REPORTS / "bundle_aware_stale_recipe_outputs.csv", stale_outputs, ["recipe", "result", "problem"])
    write_csv(REPORTS / "bundle_aware_invalid_recipe_references.csv", invalid_refs, ["recipe", "id", "problem"])

    no_recipe_outputs = []
    for b in sorted(registered):
        full = f"blockus:{b}"
        # lit states, stained lit state, lantern block variants, buttons/pressure plates may be intentional,
        # but keep this as a checklist rather than a failing test.
        if full not in recipe_outputs:
            no_recipe_outputs.append({"block": b, "reason": "possibly intentional; no recipe result found"})
    write_csv(REPORTS / "bundle_aware_registered_blocks_without_recipe_outputs.csv", no_recipe_outputs, ["block", "reason"])

    # Tool tags
    tag_roots = [
        ROOT / "src/main/resources/data/minecraft/tags/blocks",
        ROOT / "src/main/generated/data/minecraft/tags/blocks",
        ROOT / "src/main/generated/data/minecraft/tags/block",  # stale path, if still present
    ]
    bad_tag_refs = []
    for root in tag_roots:
        if not root.exists():
            continue
        for p in sorted(root.rglob("*.json")):
            obj = load_json(p)
            for ident in sorted(set(walk_ids(obj))):
                if ident.startswith("blockus:"):
                    name = ident.split(":", 1)[1]
                    if name not in registered:
                        bad_tag_refs.append({"tag_file": rel(p), "tag_value": ident, "problem": "blockus ID in tag but not bundle-aware registered"})
                elif ident.startswith("#blockus:"):
                    # This audit focuses on direct block IDs. Namespace tags can be inspected manually if needed.
                    pass
    write_csv(REPORTS / "bundle_aware_invalid_tool_tag_references.csv", bad_tag_refs, ["tag_file", "tag_value", "problem"])

    print(f"Bundle-aware registered blocks parsed: {len(registered)}")
    print(f"Bundle-aware missing loot tables: {len(missing_loot)}")
    print(f"Bundle-aware stale recipe outputs: {len(stale_outputs)}")
    print(f"Bundle-aware invalid recipe references: {len(invalid_refs)}")
    print(f"Bundle-aware invalid tool tag references: {len(bad_tag_refs)}")
    print(f"Bundle-aware registered blocks without recipe outputs: {len(no_recipe_outputs)}")
    print("Wrote bundle-aware reports to audit_reports/")

if __name__ == "__main__":
    main()
