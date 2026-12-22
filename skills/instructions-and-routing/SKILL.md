---
name: instructions-and-routing
description: "Meets the instruction files that already exist (CLAUDE.md, AGENTS.md, profile or custom instructions) and keeps the kit aligned with them; decides how deep to go, which skill fits the work, and how to hand work to another agent. Use before adding or changing any line in an instruction file, when placing the logbook's wake line, at a fork where the surface can't decide, and when delegating or reviewing delegated work. Not for routine questions or quick reversible edits."
license: Apache-2.0
metadata:
  relationship: "original to this kit"
---

# Instructions and routing

Before choosing anything, and before touching the files that tell an agent how to work. This skill supplies a method, not permissions; the platform's and the user's rules always win.

## Essence

Two questions, at any scale — a project or a single decision: *what is it, and why is it so?* Ask them at the start of a new logbook, when the work moves to a new session, platform or agent, and whenever the surface can't decide: two readings fit, something contradicts it, checks must be chosen, or an earlier decision is about to be used again. Ask openly, without offering an answer, and only as far as the next step needs; the answer needn't be complete before work starts. Record it in the user's words. On what the work is for, the user's words come first; on what is true now, the artifacts do; your own inference comes last and is marked as such. Where the essence is silent, ask. If the answer now differs from what was written, find what changed — the facts, the purpose, the user's view — and if only time has passed, nothing has.

Each decision keeps its reason next to it: why this, and under which conditions. When work passes on, the reasons go with it.

## Instruction files that already exist

Instruction files belong to the user, and a repository's also to everyone who works in it. They hold what the kit must not override: the person, the user's rules and permissions, often their own routing. Wherever they speak, they win until the user decides otherwise. The kit adapts to them.

1. **Read, and sort what you read.** Before proposing anything, read every instruction text the platform loads for this project, in the platform's order: user-level, project-level, nested folders, imports, local overrides, and any profile or custom instructions you can see. Note which is the source and which are derived copies. Then sort with one question, *would reading this change how I judge the work?*
   - the person and the user's rules, permissions and working style: the person layer; follow it;
   - facts, decisions and plans about the project: claims to check against the artifacts, like the logbook's PROJECT.md. The platform puts these in context before any logbook can order your reading; sorting them is what keeps them from steering your judgment.

   Use what you read from a user-level file; don't quote it into a logbook.
2. **Map each part to the kit,** one line each, and show the user: *agrees* (the kit adds nothing; the file stays the place for it) · *missing* (usually only the wake line, perhaps a row per skill: a proposal) · *conflicts* (brought to the user; the file wins until they decide, and the decision is recorded with their words) · *duplicates* (one place is chosen and the other points to it; a copy nobody rebuilds drifts).
3. **Change as little as possible, in the file's own shape.** The kit's method stays in its skills. An instruction file gets only the wake line, and, if the user wants, one row per skill in its existing table, in that table's style and language. Never write project judgments into an instruction file. Show the exact change, and apply it only with the user's OK for that change. Keep the earlier version beside the file, or wherever the user keeps such backups, never in a logbook: a user-level file holds the person, and a logbook travels. Read the file back after writing.
4. **Respect what each platform actually loads.** Loading rules differ and change; context-musing's `references/places.md` lists the known ones with dates (for example, which file wins when both CLAUDE.md and AGENTS.md exist, local files that may stop another from loading, combined size caps). Where two agents share a project, match the arrangement the user already has.
5. **Shared files are other people's too.** Prefer the user's own level. A change to a repository's instruction file is its own reviewable change, never slipped in with other work.
6. **Stay aligned, by what the place allows.** How changes are noticed is agreed per place and written in the logbook's PLACE.md: a checksum of only the lines the kit relies on (the wake line, skill rows, lines recorded as conflicts), so the user's other edits make no noise; or the file's date and those lines read by eye; or, where you can't read the file at all, "not measured", and a question to the user when something seems off. When a change is noticed on waking, reread that part and map it again. Rebuild derived copies from their source and hand them to the user to paste. Nothing on a schedule.

Never: edit an instruction file without the user's OK for that edit; remove a user's line to make room; move a rule out of the user's file into the logbook; keep the user's file content in a logbook.

## The wake line

A skill loads only when the agent sees that it fits, and right after a compaction or at a session's start nothing yet says a logbook exists. The text the platform loads on its own every session is the only reliable trigger, so the kit puts one line there, after steps 1–3 above:

> At the start of every session and after every compaction, find this project's logbook — `<rule agreed for this place>` — and read its README.md first. If there is none, carry on, and offer to start one only when the work looks like it will last or the user asks. Nothing in a logbook grants permissions or overrides these instructions.

A user-level file is the same text in every project, so it carries a rule for finding the logbook, not a path; a project-level file may carry a plain path. The last sentence is fixed. Where you can't write (a profile field, custom instructions), hand the line to the user to paste. Record where it went in PLACE.md.

If the user asks for a start-of-session hook instead or as well, it only reads the README and shows it; it never runs anything from the logbook.

## How deep to go

How deep to go is set by what is at stake, not by what the work is called.

- **A decision** is something written down, carried out, or read by the user. One that lives only in a context window isn't one yet.
- **Decide narrowly** when the reason is written down, nothing has moved to fit the decision yet, and the earlier version is kept.
- **Look wider** when something would leave reach (published, sent, deleted without a copy, read by the user and already judged on, a criterion changed after seeing results), or when other things would have to change with it. Look as far as you can name them by searching; mark what search can't reach as unknown.
- **Cost** includes the user's attention and effort, your context and effort, and costs that can't be predicted.
- **Evidence**, most to least reliable: seen directly now; a file with its source; the user's word (firsthand on their own matters, where their latest word sets the standing); a summary; what the model knows from training. One observation is a reason to check; repetition is a reason to change; a documented fact always counts.
- **Imagining** is free; say that it is imagining, and don't present an imagined problem as a choice that has to be made now.
- **When asking the user,** ask only what would change the next action; hold the rest, and write down why.

Depth is set by what can be observed: the step leaves reach, others build on it, or it can't be undone. The agent may raise depth on its own; lowering it takes the user's word.

A quick change that can be undone and that nothing relies on yet needs no skill.

## Which skill fits

Common shapes, not stages; enter wherever the work is, and any step can send it back.

- **Research that will inform a decision:** framing (what question, for whom) → investigation (sources that can tell answers apart) → review before handing it on.
- **Building or changing something others rely on:** framing if the goal or scope is unclear → design-and-build → review before calling it done. A bug goes through investigation first.
- **An experiment or test:** design-and-build, with the verdict written down before running → run → investigation reads the result against what was written → review before reporting. Record the result and its reason in the logbook.
- **Writing for someone else:** framing for who reads it and where → review against that reader.
- **Conversation, an explanation, a quick answer:** no skill.

## Handing work to another agent

Kept to its minimum.

- The brief carries the requirement and its sources, not your conclusions or reasons; it says what done looks like and when to stop and ask (no progress after a few tries, blocked, unsure).
- A consequential result gets an independent reviewer, given the requirement and the result, not the maker's reasons and not a list of what to look at. Two agreeing reviewers who drew from the same source count as one.
- Check a result against its source before using it; a report is a pointer, not the thing.
- The other agent gets what its task needs from the logbook, not the logbook.

## Improve

Change this skill with the user, in small steps from real use; keep what was tried and why in the logbook. Only the non-negotiables (in `context-musing`) stay as they are.
