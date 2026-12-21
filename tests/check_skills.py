"""Check that each skill folder is well-formed. Reports; never changes anything.

usage: python check_skills.py <skills folder>
Exit code 0 when every check passes, 1 otherwise.
"""
import pathlib
import re
import sys

STANDARD_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}


def check(skill_dir):
    problems = []
    f = skill_dir / "SKILL.md"
    if not f.is_file():
        return ["no SKILL.md"]
    text = f.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return ["no frontmatter"]
    fm = m.group(1)
    keys = [line.split(":", 1)[0] for line in fm.splitlines() if line and not line.startswith(" ")]
    extra = [k for k in keys if k not in STANDARD_KEYS]
    if extra:
        problems.append(f"non-standard keys: {extra}")
    name = re.search(r'^name:\s*"?([^"\n]+?)"?\s*$', fm, re.M)
    desc = re.search(r'^description:\s*"?(.*?)"?\s*$', fm, re.M)
    if not name or name.group(1) != skill_dir.name:
        problems.append("name missing or not equal to the folder name")
    elif not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name.group(1)) or len(name.group(1)) > 64:
        problems.append("name must be lowercase letters, digits and hyphens, at most 64")
    if not desc or not (1 <= len(desc.group(1)) <= 1024):
        problems.append("description missing or longer than 1,024 characters")
    body_lines = text[m.end():].count("\n")
    if body_lines > 500:
        problems.append(f"body has {body_lines} lines (recommended at most 500)")
    return problems


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    root = pathlib.Path(sys.argv[1])
    failed = False
    for d in sorted(p for p in root.iterdir() if p.is_dir()):
        problems = check(d)
        failed |= bool(problems)
        print(f"{d.name}: {'ok' if not problems else '; '.join(problems)}")
    readme = root / "context-musing" / "assets" / "logbook" / "README.md"
    if readme.is_file():
        n = len(readme.read_text(encoding="utf-8").splitlines())
        ok = n <= 60
        failed |= not ok
        print(f"logbook README: {n} lines {'ok' if ok else '(over about 60)'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
