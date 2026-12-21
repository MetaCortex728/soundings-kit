# Installing Soundings — for the agent

This file is written for an AI agent whose user has asked it to install Soundings. If you're a person, give your agent this file, or the link to it, and ask it to install the kit. It works on any platform whose agent can read files; it names none, because the agent on that platform knows its own setup better than this file could.

This is a method, not a permission. Your platform's rules and your user's rules come first. Nothing below is written, downloaded or changed without the user's OK for that step.

## What gets installed

Six skill folders, and an empty logbook made from the kit's template. Each skill folder is a standard skill (a `SKILL.md` using only the standard frontmatter keys, plus any files beside it):

`context-musing` · `instructions-and-routing` · `adaptive-framing` · `evidence-led-investigation` · `scoped-design-and-build` · `review-and-improve`

The skills are in the kit's `skills/` folder; the logbook template is inside `context-musing`, at `assets/logbook/`. Nothing else in the kit needs installing.

## Steps

1. **Get the kit's files.** If they aren't already on this machine, say where you'd fetch them from (the repository the user gave you) and how big that is, and fetch only with the user's OK.
2. **Find where your platform reads skills.** Use what you know of your own platform and its current documentation. `skills/context-musing/references/places.md` lists places known when it was last checked; treat it as a hint, not a fact. If you can't tell, ask the user. Ask, too, whether they want the skills for all their work (user level) or for one project.
3. **Look for skills with the same names** in that place, and anywhere else your platform loads skills from. If any of the six names is already taken, stop and show the user which ones and where. Don't overwrite, rename or remove anything of theirs; let them decide.
4. **Show the plan:** which folders go where, and whether anything is skipped. Install only after the user says yes. Where the platform takes uploads instead of folders, prepare one ZIP per skill folder and hand them over with the steps to upload.
5. **Copy, then check.** Copy the six folders as they are. Read back what arrived: the same files, the same sizes.
6. **Create the logbook.** Ask where it should live, offering the default rule from `skills/context-musing/references/places.md`: `~/logbook/<project>/`, where `<project>` is the main repository's folder name inside a git repository, otherwise the working folder's name, and `_general` in the home folder. If the skills were installed for all the user's work and there's no project yet, create the root (`~/logbook/`) and `_general/`. Copy `skills/context-musing/assets/logbook/` there as it is: `README.md`, `PLACE.md`, `PROJECT.md`, `WAKE.md`, `INDEX.md`, and the folders `records/`, `now/` and `_under/`. If a logbook already exists at that place, don't overwrite it; show what's there and ask. Where the platform has no files of its own, agree with the user where the logbook will be kept, and hand over the template.
7. **Report** what was installed and created, where, and anything you couldn't check.

## What installing doesn't do

Installing leaves the logbook as the template: it doesn't fill it in, and it doesn't touch instruction files. When the user wants to begin:
- the first agreement fills the logbook (`context-musing`): the essence in the user's words, what counts as success, who decides what, what to keep about the user, and the place's defaults;
- the line that makes the agent open the logbook after every break is proposed through `instructions-and-routing`, after reading the instruction files the platform already loads, and written only with the user's OK.

Offer these as the next step; don't do them as part of the install.

## Updating

The kit is meant to be changed by the people who use it, so an installed skill may have been edited. Before updating, compare the installed folders with the new ones and show the user what differs. Never overwrite their changes without asking; offer to keep theirs, take the new version, or show both side by side.

## Removing

Show the user the six folders you'd remove. Remove them only with their OK, and only those folders. Logbooks hold the user's records once they're in use: leave them alone unless the user asks, and then follow the logbook's own rule for removal.
