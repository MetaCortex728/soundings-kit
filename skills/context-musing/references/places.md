# Known places

Defaults the agent may offer at the first agreement. They are a convenience, not a definition: the user can accept or change any of them, and a place not listed here gets no default; the agent asks. What was agreed goes in the logbook's PLACE.md.

Each entry says when it was last checked and from what. Platforms change monthly; check again before relying on a detail. The kit's core (the logbook's reading order, the non-negotiables, agreeing what a place leaves undefined) doesn't depend on anything here; a platform nobody has checked is simply "not checked".

## The logbook's default location (any local agent)

`~/logbook/<project>/`, where `<project>` is the main repository's folder name inside a git repository or any of its worktrees (the parent of `git rev-parse --git-common-dir`), otherwise the working folder's name; a session started in the home folder uses `~/logbook/_general/`. If a logbook of that name already belongs to another path, add `-2`, `-3`. Kept outside repositories so private records don't travel with shared copies. The person layer, if it has no other home, is `~/logbook/PERSON.md`.

## Claude Code (local)

*Last checked 2026-12, from the Claude Code documentation as summarized in a survey; the two AGENTS.md details below weren't checked against the documentation directly.*
- Instruction files: `CLAUDE.md` layers (user, project, nested), concatenated. Reported, not checked: `AGENTS.md` is read natively only when there is no `CLAUDE.md`, unless imported with `@AGENTS.md`; a `CLAUDE.local.md` can stop `AGENTS.md` from loading. A `CLAUDE.md` that only *tells* the agent to read another file is unreliable; use an import.
- Skills: `~/.claude/skills/`, a project's `.claude/skills/`, or plugins.
- Transcripts: `~/.claude/projects/`. Compaction may be manual or automatic, depending on settings.
- Hooks: a start-of-session hook is available, if the user asks for one (read-only; see `instructions-and-routing`).

## Codex (local)

*Last checked 2026-12, from the Codex documentation.*
- Instruction files: `~/.codex/AGENTS.md`, then one `AGENTS.md` per folder from the repository root to the working folder, joined under a 32 KiB combined cap; keep additions tiny.
- Skills: `~/.agents/skills/`, or a repository's `.agents/skills/`. The default skill listing may show names without descriptions, so a skill's name carries its trigger.
- Cloud tasks can't reach a local logbook: they report what should be recorded, and a local turn records it.

## claude.ai

*Last checked 2026-12, from the claude.ai help pages and one direct upload.*
- Instructions: profile preferences or project instructions.
- Skills: upload each skill folder as a ZIP (code execution must be on). Only the six standard frontmatter keys are accepted.
- No local files: a logbook is uploaded or kept elsewhere and read in (ask first, PLACE.md). Account memory is read as part of the person layer, never as the record.

## OpenAI dots

*Last checked 2026-12, from OpenAI's help pages and one third-party write-up.*
- Instructions: custom instructions in the app.
- Skills: through plugins; local skills only while the local computer is connected.
- The dot's own notes can't be viewed or edited, so they are never the record; keep the logbook elsewhere and read it in.

## A shared channel folder

*Some chat apps give an agent a folder shared with the user or other tools. Not checked against any one product.*
- Several writers, last write wins: re-read a file right before changing it, keep the edit small, read it back.
- Usually no shell, so instruction-file changes are noticed by date and by eye, or by asking the user.
