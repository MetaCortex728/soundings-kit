"""Release scan for soundings-kit. Reports; never changes anything.

usage: python release_scan.py <tree> [--terms <file outside the repository>]

The terms file holds the maintainer's private names, one per line, so this public script never lists them.
A line "allow: <exact line>" allows that one line (for example the NOTICE copyright line) to contain a term.
Exit code 0 when nothing is found, 1 otherwise.
"""
import argparse
import pathlib
import re
import subprocess
import sys

TEXT_SUFFIXES = {".md", ".txt", ".py", ".json", ".yaml", ".yml", ".toml", ""}
BLOCKED_NAMES = {".DS_Store", "Thumbs.db", "desktop.ini"}
BLOCKED_SUFFIXES = {".zip"}
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".heic"}

PATTERNS = {
    "personal path (Windows user folder)": re.compile(r"[A-Za-z]:\\Users\\[^\\\s]+", re.I),
    "personal path (macOS user folder)": re.compile(r"/Users/(?!<)[A-Za-z0-9._-]+"),
    "personal path (Linux home folder)": re.compile(r"/home/(?!<)[A-Za-z0-9._-]+"),
    "drive path other than C:": re.compile(r"\b[D-Zd-z]:\\"),
    "e-mail address": re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    "Hangul": re.compile(r"[\u1100-\u11FF\u3130-\u318F\uAC00-\uD7AF]"),
    "Japanese kana": re.compile(r"[\u3040-\u30FF]"),
    "CJK ideographs": re.compile(r"[\u4E00-\u9FFF]"),
    "private key block": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "likely API key or token": re.compile(
        r"\b(?:sk-[A-Za-z0-9_-]{20,}|ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|AKIA[0-9A-Z]{16}|xox[baprs]-[A-Za-z0-9-]{10,})"
    ),
}
NOREPLY = re.compile(r"^[0-9]+\+[A-Za-z0-9-]+@users\.noreply\.github\.com$")


def load_terms(path):
    terms, allowed = [], set()
    if not path:
        return terms, allowed
    for raw in pathlib.Path(path).read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("allow:"):
            allowed.add(line[len("allow:"):].strip())
        else:
            terms.append(line)
    return terms, allowed


def scan_text(label, text, terms, allowed, findings):
    for n, line in enumerate(text.splitlines(), 1):
        stripped = line.strip()
        for name, pat in PATTERNS.items():
            for m in pat.finditer(line):
                if name == "e-mail address" and NOREPLY.match(m.group(0)):
                    continue
                findings.append(f"{label}:{n}: {name}: {m.group(0)[:60]}")
        if stripped in allowed:
            continue
        for t in terms:
            if re.search(r"(?<![A-Za-z0-9])" + re.escape(t) + r"(?![A-Za-z0-9])", line, re.I):
                findings.append(f"{label}:{n}: private term")


def scan_tree(root, terms, allowed, findings):
    for p in sorted(root.rglob("*")):
        if ".git" in p.parts or not p.is_file():
            continue
        rel = p.relative_to(root).as_posix()
        if p.name in BLOCKED_NAMES or p.suffix.lower() in BLOCKED_SUFFIXES:
            findings.append(f"{rel}: file that shouldn't ship")
            continue
        if p.suffix.lower() in IMAGE_SUFFIXES:
            findings.append(f"{rel}: image, check its metadata by hand")
            continue
        if p.suffix.lower() in TEXT_SUFFIXES or p.name in {"LICENSE", "NOTICE"} or p.name.startswith("LICENSE."):
            try:
                text = p.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                findings.append(f"{rel}: not UTF-8 text")
                continue
            scan_text(rel, text, terms, allowed, findings)
        else:
            findings.append(f"{rel}: unknown file type, check by hand")


def git(root, *args):
    r = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, encoding="utf-8")
    return r.stdout if r.returncode == 0 else None


def scan_git(root, terms, allowed, findings):
    if git(root, "rev-parse", "--git-dir") is None:
        return
    emails = git(root, "log", "--all", "--format=%ae%n%ce") or ""
    for e in sorted(set(filter(None, emails.splitlines()))):
        if not NOREPLY.match(e):
            findings.append(f"git: author/committer e-mail is not a noreply address: {e}")
    names = git(root, "log", "--all", "--format=%an%n%cn") or ""
    for nm in sorted(set(filter(None, names.splitlines()))):
        scan_text("git author/committer name", nm, terms, allowed, findings)
    messages = git(root, "log", "--all", "--format=%B") or ""
    scan_text("git commit messages", messages, terms, allowed, findings)
    history = git(root, "log", "--all", "-p", "--format=") or ""
    # drop the +/- diff markers so an allowed line matches exactly
    history = "\n".join(l[1:] if l[:1] in "+-" and l[:3] not in ("+++", "---") else l for l in history.splitlines())
    scan_text("git history (diffs)", history, terms, allowed, findings)
    tags = git(root, "tag", "-n99") or ""
    scan_text("git tags", tags, terms, allowed, findings)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tree")
    ap.add_argument("--terms")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    root = pathlib.Path(a.tree).resolve()
    terms, allowed = load_terms(a.terms)
    findings = []
    scan_tree(root, terms, allowed, findings)
    scan_git(root, terms, allowed, findings)
    for f in findings:
        print(f)
    print(f"{len(findings)} finding(s); private terms checked: {len(terms)}")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
