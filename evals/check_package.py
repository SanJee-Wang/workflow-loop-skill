"""Validate the local AIEF skill package. Run with Python 3.9+."""

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit


STEP_COUNTS = {
    "feature": 10, "implementation": 6, "bug-fix": 8, "refactoring": 8, "prototype": 6,
    "review": 6, "verification": 6, "security-audit": 6, "investigation": 6,
    "architecture": 7, "technical-evaluation": 6, "perf-issue": 8, "hillclimb": 10,
    "eval": 9, "release": 7, "migration": 9, "resume": 8,
}
PLAYBOOKS = set(STEP_COUNTS)
METHODS = set("brainstorming investigation specification architecture-design planning implementation "
              "tdd debugging code-review verification security-analysis benchmarking eval-design "
              "experiment-management prototyping git-workflow technical-writing state-recovery "
              "engineering-records".split())


def local_links(path, text):
    body = re.sub(r"^```[^\n]*\n.*?^```[^\n]*$", "", text, flags=re.M | re.S)
    for match in re.finditer(r"\[[^]\n]*\]\((<[^>\n]+>|[^)\s]+)\)", body):
        ref = match[1].strip("<>")
        url = urlsplit(ref)
        if not url.scheme and not url.netloc and url.path:
            yield (path.parent / unquote(url.path)).resolve()


def check_frontmatter(path, text, errors):
    block = re.match(r"\A---\s*\n(.+?)\n---\s*\n", text, re.S)
    if not block:
        errors.append(f"{path}: missing YAML frontmatter")
        return
    name = re.search(r"^name:\s*([^\n]+)$", block[1], re.M)
    description = re.search(r"^description:[ \t]*(\S[^\n]*)$", block[1], re.M)
    if not name or name[1].strip().strip("\"'") != path.parent.name:
        errors.append(f"{path}: name must match {path.parent.name}")
    if not description:
        errors.append(f"{path}: missing description")


def check_steps(path, text, errors):
    fields = ("步骤", "输入", "必需", "条件", "产物", "通过条件")
    rows = []
    in_table = False
    for lineno, line in enumerate(text.splitlines(), 1):
        if not line.startswith("|"):
            in_table = False
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) == len(fields) and all(key in cell for key, cell in zip(fields, cells)):
            in_table = True
            continue
        if not in_table or all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells):
            continue
        if len(cells) != len(fields) or not all(cells):
            errors.append(f"{path}:{lineno}: step requires six populated fields")
            continue
        rows.append(cells[0])
        if "`" in cells[3] and not re.search(r"[\(（][^（）()]+[\)）]", cells[3]):
            errors.append(f"{path}:{lineno}: conditional method lacks its trigger")
        for cell in cells[2:4]:
            ids = re.findall(r"`([a-z][a-z0-9-]*)`", cell)
            if cell not in {"无", "—", "-", "无。"} and not ids:
                errors.append(f"{path}:{lineno}: binding has no method ID: {cell}")
            for method in ids:
                if method not in METHODS:
                    errors.append(f"{path}:{lineno}: unknown method {method}")
    expected = STEP_COUNTS.get(path.stem)
    if expected is not None:
        numbers = [re.match(r"(\d+)\.", cell) for cell in rows]
        if [int(n[1]) if n else None for n in numbers] != list(range(1, expected + 1)):
            errors.append(f"{path}: expected steps 1 through {expected} in order")
    return len(rows)


def audit(root):
    errors = []
    skills = root / "skills"
    entry = skills / "engineering" / "SKILL.md"
    refs = entry.parent / "references"
    routing = refs / "routing.md"
    registry = refs / "skills.md"
    playbooks = {p.stem: p for p in (refs / "playbooks").glob("*.md")}
    methods = {p.parent.name: p for p in (skills / "shared").glob("*/SKILL.md")}
    discovery = root / ".agents/skills/engineering/SKILL.md"
    if not discovery.is_file() or discovery.resolve() != entry.resolve():
        errors.append(".agents/skills/engineering/SKILL.md does not resolve to the package entry")
    for noun, found, expected in [("playbooks", set(playbooks), PLAYBOOKS), ("methods", set(methods), METHODS)]:
        if found != expected:
            errors.append(f"{noun}: missing {sorted(expected-found)}, unexpected {sorted(found-expected)}")

    paths = {entry, routing, registry}
    for directory in (skills, root / "policies", root / "templates"):
        paths.update(directory.rglob("*.md"))
    links = {}
    step_count = 0
    for path in sorted(paths):
        if not path.is_file():
            errors.append(f"missing file: {path.relative_to(root)}")
            continue
        body = path.read_text(encoding="utf-8")
        if path.name == "SKILL.md":
            check_frontmatter(path, body, errors)
        if path.parent == refs / "playbooks":
            step_count += check_steps(path, body, errors)
        if path in (routing, registry):
            catalog = playbooks if path == routing else methods
            for name, destination in catalog.items():
                rows = re.findall(rf"^\|\s*\[`?{re.escape(name)}`?\]\(([^)]+)\)", body, re.M)
                if len(rows) != 1 or (path.parent / rows[0]).resolve() != destination.resolve():
                    errors.append(f"{path.relative_to(root)}: {name} must map once to {destination.relative_to(root)}")
        targets = links[path] = set(local_links(path, body))
        for target in sorted(targets):
            if not target.exists():
                errors.append(f"{path.relative_to(root)}: missing linked target {target}")

    for index, expected in [(entry, {routing, registry}), (routing, set(playbooks.values())), (registry, set(methods.values()))]:
        missing = {p.resolve() for p in expected} - links.get(index, set())
        for target in sorted(missing):
            errors.append(f"{index.relative_to(root)}: missing direct link to {target}")
    return errors, (len(playbooks), len(methods), step_count)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path, default=Path(__file__).resolve().parents[1])
    root = parser.parse_args().root.resolve()
    errors, counts = audit(root)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"PASS: project entry, {counts[0]} playbooks, {counts[1]} methods, {counts[2]} bound steps and local links")
    return 0


if __name__ == "__main__":
    sys.exit(main())
