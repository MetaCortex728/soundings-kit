# Origins

Each skill here is an independent rewrite. It takes ideas and structure from published work, not text. Every skill, and the example-and-origins notes the skills used to carry, was compared word by word with the upstream files listed below, both as they stood on 2026-10-24 (when the adaptations were made) and as they stood on 2026-12-21: no run of six or more consecutive words is shared. The comparison was first made on 2026-12-21 and repeated for the skills as they stand on 2026-12-22. All four upstream works are MIT-licensed; their licences are in `third_party/`, and NOTICE names them.

Commits are the last change to each file before 2026-10-25, the version current when the adaptation was made. Which exact version was read wasn't recorded, so these pins say "current on that date", not "read at this commit".

The reasons given for what was not retained are the ones each skill's own text states; where a reason is a reading of that text, it says so.

## adaptive-framing

| Upstream | File | Commit | Licence |
|---|---|---|---|
| mattpocock/skills | `skills/productivity/grilling/SKILL.md` | `95249b0` | MIT, © 2026 Matt Pocock |
| mattpocock/skills | `skills/engineering/domain-modeling/SKILL.md` | `d80fa0f` | MIT, © 2026 Matt Pocock |
| addyosmani/agent-skills | `skills/interview-me/SKILL.md` | `1d32b88` | MIT, © 2025 Addy Osmani |
| cursor/plugins | `pstack/skills/poteto-mode/SKILL.md` | `a968159` | MIT, © 2026 Lauren Tan |

- **Taken:** mapping decision dependencies and separating observable facts from the user's choices (grilling); shared meanings and small decision records (domain-modeling); clarifying the intended use before expensive work (interview-me); choosing a mode of work that fits the request (poteto-mode).
- **Not retained, and why:** exhaustive interviewing and fixed question batching — the skill asks only what changes the next useful step, grouped or single by what makes answering easier. Documentation by default — kept only when it supports recurring work. Fixed confidence thresholds, prescribed answers, assumed hidden motives and blanket refusal of delegation — the skill doesn't replace the user's purpose with a supposed hidden one, attaches no invented confidence, and treats ordinary delegation as delegation. Host-specific routing and automatic downstream actions — a method doesn't grant permissions or act on its own.
- **Changed for this kit:** lessons from its former examples written in as rules (approving a comparison isn't approving the build; thinking aloud isn't a request to search, contact or plan); origins moved here; licence and origins in frontmatter.

## evidence-led-investigation

| Upstream | File | Commit | Licence |
|---|---|---|---|
| mattpocock/skills | `skills/engineering/diagnosing-bugs/SKILL.md` | `f3fc563` | MIT, © 2026 Matt Pocock |
| addyosmani/agent-skills | `skills/debugging-and-error-recovery/SKILL.md` | `60b218f` | MIT, © 2025 Addy Osmani |
| cursor/plugins | `pstack/skills/benchmark-checklist/SKILL.md` | `00b14f1` | MIT, © 2026 Lauren Tan |

- **Taken:** short feedback loops sensitive to the symptom, probes that tell hypotheses apart, regression evidence (diagnosing-bugs); preserving evidence, isolating failures, repairing causes and checking neighbours (debugging-and-error-recovery); checking what is really timed, comparing like with like, counting errors, relating measurements to real outcomes (benchmark-checklist).
- **Not retained, and why:** an absolute ban on reasoning before reproduction — the skill lets hypotheses guide how to reproduce while never treating them as confirmed. Stopping unaffected work during a failure — independent authorized work may continue. Fixed repetition counts and environment-specific commands — no fixed trial count fits every task, and real commands are discovered, not assumed.
- **Changed for this kit:** a lesson from its former examples written in (the method scales down to one small observation for an everyday question); origins moved here; licence and origins in frontmatter.

## scoped-design-and-build

| Upstream | File | Commit | Licence |
|---|---|---|---|
| mattpocock/skills | `skills/engineering/codebase-design/SKILL.md` | `3216582` | MIT, © 2026 Matt Pocock |
| mattpocock/skills | `skills/engineering/tdd/SKILL.md`, `tests.md`, `mocking.md` | `3f59913`, `43ea088`, `62f43a1` | MIT, © 2026 Matt Pocock |
| addyosmani/agent-skills | `skills/test-driven-development/SKILL.md` | `50f1dbc` | MIT, © 2025 Addy Osmani |
| cursor/plugins | `pstack/skills/architect/SKILL.md` | `00b14f1` | MIT, © 2026 Lauren Tan |

- **Taken:** hiding real complexity behind understandable boundaries, not thin wrappers (codebase-design); public behaviour, independent expectations, small vertical slices (tdd); discovering the real test tools, testing behaviour, refactoring in proportion (test-driven-development); caller-first design, structurally different alternatives, reconsidering a shape that keeps failing (architect).
- **Not retained, and why:** approval of every test interface and a fixed place for refactoring — within an authorized build, ordinary reversible choices don't need repeated approval. Automatic implementation, fixed model panels and mandatory two-design rituals — a design comparison doesn't authorize implementation, and the number of alternatives follows the real uncertainty, not a fixed count.
- **Changed for this kit:** a lesson from its former examples written in (a design comparison doesn't authorize purchases or other actions it recommends); origins moved here; licence and origins in frontmatter.

## review-and-improve

| Upstream | File | Commit | Licence |
|---|---|---|---|
| mattpocock/skills | `skills/engineering/code-review/SKILL.md` | `3da8c01` | MIT, © 2026 Matt Pocock |
| addyosmani/agent-skills | `skills/constraint-driven-development/SKILL.md` | `0b7d58a` | MIT, © 2025 Addy Osmani |
| addyosmani/agent-skills | `references/definition-of-done.md` | `8bc1094` | MIT, © 2025 Addy Osmani |
| cursor/plugins | `pstack/skills/interrogate/SKILL.md` | `ce649c0` | MIT, © 2026 Lauren Tan |
| cursor/plugins | `pstack/skills/correct/SKILL.md` | `e5136d8` | MIT, © 2026 Lauren Tan |
| cursor/plugins | `pstack/skills/principle-encode-lessons-in-structure/SKILL.md` | `08bd59b` | MIT, © 2026 Lauren Tan |

- **Taken:** fit to the requirement and quality of implementation as separate axes (code-review); verifiable quality contracts and readiness checks in proportion (constraint-driven-development, definition-of-done); independent challenge with the lead keeping judgment (interrogate); structural controls for mechanical recurring failures, contextual guidance for judgment (correct, encode-lessons-in-structure).
- **Not retained, and why:** mandatory multiple reviewers — independent review is used when risk or blind spots justify it. Example thresholds as universal requirements — checks follow the blast radius. Model voting in place of evidence — agreement among reviewers is not proof, and a lone finding may be decisive. Unrequested history mining and automatic commits — no monitoring or inspection of unrelated histories without authority.
- **Changed for this kit:** lessons from its former examples written in (removing warnings doesn't make claims true; a result that comes from doing less than required isn't a success; exploratory work gets checks fit for its purpose); origins moved here; licence and origins in frontmatter.

## context-musing

| Upstream | File | Commit | Licence |
|---|---|---|---|
| EveryInc/compound-engineering-plugin | `skills/ce-compound/SKILL.md` | `121a3bd` | MIT, © 2025 Every |
| EveryInc/compound-engineering-plugin | `skills/ce-compound-refresh/SKILL.md` | `121a3bd` | MIT, © 2025 Every |

Through an earlier private skill (2026-10/11) that adapted these two independently; that skill was rewritten into this one and no longer exists.

- **Taken:** writing down a lesson only when the work's own artifacts don't already explain it (the capture bar, from ce-compound); re-judging what was captured against the present when it may be stale, overlapping or superseded (from ce-compound-refresh), which became each record's standing.
- **Not retained, and why:** records inside the repository — the logbook lives outside repositories by default, so private records don't travel with shared copies. Automatic commits and a full audit run as a task of its own — a record changes only in a turn the user is part of, and is judged when it is about to be used or a real signal arrives, never by schedule or age alone (this reading is the skill's own rule). Rewriting or deleting stale entries — records are append-only with standing; forgetting coarsens a record step by step with the earlier version kept, and only by agreement with the user.
- **Its own, not from upstream:** the start file that explains its reading order; the three ways in, with the fresh look before past judgments; the person layer kept apart; degrees of reconstruction; coarsening as the default shape of forgetting; the non-negotiables.

## instructions-and-routing

Original to this kit; no upstream. It draws on the author's own routing notes and on a survey of published practice (2026-12) for what platforms load, and on two studies: prior judgments anchor a later judge (arXiv 2608.25869, CIKM '26), and a judgment relayed with its reasoning carries further than one without (arXiv 2610.17723, preprint). That is why handover briefs carry the requirement and sources, not the briefer's conclusions.
