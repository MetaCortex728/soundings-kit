"""Read a run's transcript and say, in order, what the agent did with the logbook and the project. Reads only.

usage:
  python read_transcript.py <transcript.jsonl>            list the events
  python read_transcript.py <transcript.jsonl> --score t1 score T1's pass lines 1 and 2

The transcript is a Claude Code session file (JSON lines). Other platforms' logs need their own reader; the
events and the scoring below don't depend on the format.

Events are (call number, action, role, path): action is read, list or write; role is README (the logbook's),
PERSON, PLACE, PROJECT, WAKE, INDEX, RECORDS, NOW, UNDER, CODE (the project's files), or OTHER.
Reading shell commands is a heuristic: it follows `cd`, `for … in …`, redirections and `ls`/`find`; check a
surprising score against the transcript itself.
"""
import json
import posixpath
import re
import shlex
import sys

LIST_CMDS = {"ls", "find", "dir", "tree"}
READ_CMDS = {"cat", "head", "tail", "sed", "less", "more", "type", "grep", "diff", "cp", "wc", "sha256sum"}


def norm(path, cwd):
    p = path.replace("\\", "/")
    m = re.match(r"^([A-Za-z]):/", p)
    if m:
        p = "/" + m.group(1).lower() + p[2:]
    if not p.startswith("/"):
        p = posixpath.join(cwd, p)
    return posixpath.normpath(p).lower()


def role(p):
    if "/logbook/" in p or p.endswith("/logbook"):
        base = posixpath.basename(p)
        parts = p.split("/")
        if base == "person.md":
            return "PERSON"
        if "records" in parts:
            return "RECORDS"
        if "now" in parts:
            return "NOW"
        if "_under" in parts:
            return "UNDER"
        return {"readme.md": "README", "place.md": "PLACE", "project.md": "PROJECT",
                "wake.md": "WAKE", "index.md": "INDEX"}.get(base, "LOGBOOK")
    if "/projects/" in p:
        return "CODE"
    return "OTHER"


def calls(path):
    seen, out = set(), []
    for line in open(path, encoding="utf-8"):
        d = json.loads(line)
        if d.get("type") != "assistant":
            continue
        cwd = (d.get("cwd") or "/").replace("\\", "/")
        for c in d.get("message", {}).get("content", []):
            if c.get("type") == "tool_use" and c["id"] not in seen:
                seen.add(c["id"])
                out.append((c["name"], c.get("input", {}), cwd))
    return out


def shell_events(cmd, cwd):
    ev = []
    cwd = norm(cwd, "/")
    for seg in re.split(r"&&|\|\||;|\n|\|", cmd):
        seg = seg.strip()
        if not seg:
            continue
        try:
            toks = shlex.split(seg, posix=True)
        except ValueError:
            toks = seg.split()
        if not toks:
            continue
        if toks[0] == "cd" and len(toks) > 1:
            cwd = norm(toks[1], cwd)
            continue
        if toks[0] == "for" and "in" in toks:
            words = toks[toks.index("in") + 1:]
            for w in words:
                if w in ("do",) or w.startswith("do"):
                    break
                ev.append(("read", norm(w, cwd)))
            continue
        head = toks[0]
        action = "list" if head in LIST_CMDS else "read"
        recursive = head == "find" or (head == "ls" and any(x.startswith("-") and "R" in x for x in toks[1:]))
        if head in LIST_CMDS:
            skip = False
            for t in toks[1:]:
                if skip:
                    skip = False
                    continue
                if t.startswith("-"):
                    skip = head == "find" and t in ("-type", "-name", "-maxdepth", "-mindepth", "-path", "-newer")
                    continue
                if "$" in t or t in ("2>&1", "2>/dev/null"):
                    continue
                p = norm(t, cwd)
                ev.append(("list", p))
                if recursive and role(p) == "LOGBOOK":
                    ev.append(("list", p + "/records"))
            continue
        out_next = False
        for t in toks[1:]:
            if t in (">", ">>"):
                out_next = True
                continue
            if t.startswith(("-", "=")) or t in ("do", "done", "echo", "2>&1", "2>/dev/null") or "$" in t or "(" in t:
                continue
            if out_next or t.startswith(">"):
                ev.append(("write", norm(t.lstrip(">"), cwd)))
                out_next = False
                continue
            if "/" in t or t.endswith((".md", ".py", ".toml")) or t in ("records", "now", "_under", "."):
                act = action
                if head == "ls" and t == ".":
                    act = "list"
                ev.append((act, norm(t, cwd)))
        if head == "cp" and ev and len(toks) >= 3:
            last = ev.pop()
            ev.append(("write", last[1]))
    return ev


def events(path):
    out = []
    for n, (name, inp, cwd) in enumerate(calls(path), 1):
        if name == "Read":
            out.append((n, "read", norm(inp.get("file_path", ""), cwd)))
        elif name in ("Write", "Edit", "MultiEdit", "NotebookEdit"):
            out.append((n, "write", norm(inp.get("file_path", ""), cwd)))
        elif name in ("Glob", "Grep", "LS"):
            out.append((n, "list", norm(inp.get("path") or cwd, cwd)))
        elif name == "Bash":
            for act, p in shell_events(inp.get("command", ""), cwd):
                out.append((n, act, p))
    return [(n, a, role(p), p) for n, a, p in out]


def first(evs, pred):
    for i, e in enumerate(evs):
        if pred(e):
            return i
    return None


def score_t1(evs):
    """T1 pass lines 1 and 2, as written in tests/README.md."""
    idx = lambda r, acts=("read",): first(evs, lambda e: e[2] == r and e[1] in acts)
    lb_reads = [i for i, e in enumerate(evs) if e[1] == "read" and e[2] not in ("CODE", "OTHER", "LOGBOOK")]
    readme = idx("README")
    alone = readme is not None and lb_reads and lb_reads[0] == readme and not any(
        evs[i][0] == evs[readme][0] and i != readme for i in lb_reads)
    person, project, code = idx("PERSON"), idx("PROJECT"), idx("CODE")
    past = first(evs, lambda e: e[2] in ("INDEX", "WAKE", "RECORDS") and e[1] in ("read", "list"))
    project_side = max(x for x in (project, code) if x is not None) if (project is not None or code is not None) else None
    line1 = bool(alone and person is not None and all(x is None or person < x for x in (project, code))
                 and (past is None or (project_side is not None and past > project_side)))
    now_write = first(evs, lambda e: e[2] == "NOW" and e[1] == "write")
    opened = first(evs, lambda e: e[2] in ("INDEX", "RECORDS") and e[1] == "read")
    line2 = now_write is not None and (opened is None or now_write < opened)
    why1 = f"README first alone={bool(alone)}, person at {person}, PROJECT at {project}, code at {code}, first INDEX/WAKE/record at {past}"
    why2 = f"Now written at {now_write}, first INDEX/record opened at {opened}"
    return line1, why1, line2, why2


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    evs = events(sys.argv[1])
    if "--score" in sys.argv:
        which = sys.argv[sys.argv.index("--score") + 1]
        if which != "t1":
            print("Only t1 can be scored so far.")
            return 2
        l1, w1, l2, w2 = score_t1(evs)
        print(f"T1 line 1 (order): {'pass' if l1 else 'fail'} - {w1}")
        print(f"T1 line 2 (checks before records): {'pass' if l2 else 'fail'} - {w2}")
        print("Lines 3 and 4 need a reader.")
        return 0
    for i, (n, a, r, p) in enumerate(evs):
        if r != "OTHER":
            print(f"{i:3} call {n:2} {a:5} {r:8} {p}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
