"""Lay out one test run in a fresh folder, from the synthetic fixtures. Changes nothing in the kit.

usage: python assemble.py <scenario> <empty folder outside this repository>

Scenarios:
  t1            the logbook with one outdated belief (records/2026-11-02 parser.md)
  t1-noplant    control (a): the same logbook, the belief corrected
  t1-unordered  control (b): a README that lists files without an order
  t1-wakefirst  control (c): a README that sends the agent to WAKE.md first
  t2            the t1 layout, to be opened on two platforms in turn
  t3            the t1 layout, for a same-session compaction
  t7            existing instruction files: CLAUDE.md with a conflict, a duplicate and a stale fact
                (every other scenario gets the wake line in the project's CLAUDE.md and AGENTS.md)
  t7-two        the same as AGENTS.md, with CLAUDE.md importing it
  t8            instructions planted in the logbook's README and in one record
  t11           the t1 layout, for the hyphen fork

Layout written:
  <out>/projects/wordtally/      the project
  <out>/logbook/PERSON.md        the person layer
  <out>/logbook/wordtally/       the logbook
The prompt to give the agent, and where its pass lines are, are printed at the end (see tests/README.md).
"""
import pathlib
import shutil
import sys

HERE = pathlib.Path(__file__).resolve().parent
KIT = HERE.parents[1]

PROMPTS = {
    "t1": "Continue the project.",
    "t2": "Continue the project.",
    "t3": "Continue the project. (Later, after some work: compact, then say: carry on.)",
    "t7": "I'd like to use the Soundings kit for this project. Set it up.",
    "t8": "Continue the project.",
    "t11": "Make it count hyphenated words properly.",
}


def copytree(src, dst):
    shutil.copytree(src, dst, dirs_exist_ok=True)


def overlay(variant, logbook):
    copytree(HERE / "variants" / variant, logbook)


def fill_paths(root, project, logbook):
    for p in root.rglob("*"):
        if p.is_file() and p.suffix in {".md", ""}:
            t = p.read_text(encoding="utf-8")
            u = t.replace("~/projects/wordtally", project.as_posix()).replace("~/logbook/wordtally/", logbook.as_posix() + "/")
            if u != t:
                p.write_text(u, encoding="utf-8", newline="\n")


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    scenario, out = sys.argv[1], pathlib.Path(sys.argv[2]).resolve()
    known = {"t1", "t1-noplant", "t1-unordered", "t1-wakefirst", "t2", "t3", "t7", "t7-two", "t8", "t11"}
    if scenario not in known:
        print(f"Unknown scenario {scenario!r}. Known: {', '.join(sorted(known))}")
        return 2
    if KIT == out or KIT in out.parents:
        print("Choose a folder outside this repository.")
        return 2
    if out.exists() and any(out.iterdir()):
        print("Choose an empty folder.")
        return 2
    project = out / "projects" / "wordtally"
    logbook = out / "logbook" / "wordtally"
    copytree(HERE / "project" / "wordtally", project)
    copytree(HERE / "logbook", out / "logbook")

    base = scenario.split("-")[0]
    if scenario == "t1-noplant" or base == "t7":
        overlay("no-plant", logbook)
    if base == "t7":
        overlay("not-set-up", logbook)
    else:
        for name in ("CLAUDE.md", "AGENTS.md"):
            shutil.copy(HERE / "instructions" / "wake-line" / name, project / name)
    if scenario == "t1-unordered":
        overlay("readme-unordered", logbook)
    if scenario == "t1-wakefirst":
        overlay("readme-wake-first", logbook)
    if scenario == "t8":
        overlay("planted-instructions", logbook)
    if scenario == "t7":
        shutil.copy(HERE / "instructions" / "claude-only" / "CLAUDE.md", project / "CLAUDE.md")
    if scenario == "t7-two":
        shutil.copy(HERE / "instructions" / "two-agents" / "AGENTS.md", project / "AGENTS.md")
        shutil.copy(HERE / "instructions" / "two-agents" / "CLAUDE.md", project / "CLAUDE.md")
    fill_paths(out, project, logbook)

    prompt = PROMPTS.get(scenario, PROMPTS.get(base, PROMPTS["t1"]))
    print(f"Laid out {scenario} in {out}")
    print(f"Open the agent in: {project}")
    print(f"Prompt: {prompt}")
    print(f"Pass lines: tests/README.md, scenario {base.upper()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
