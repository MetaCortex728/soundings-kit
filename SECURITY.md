# Reporting a problem

This kit is a set of instructions that agents follow, so a flaw in it can become a flaw in everyone's setup: a way to make an agent skip its checks, act on text planted in a logbook, leak what it read from a user's files, or change instruction files without asking.

If you find one, please report it privately through GitHub's private vulnerability reporting on this repository (the "Security" tab, "Report a vulnerability"), not in a public issue. Include what you did, what the agent did, and on which platform.

Things the kit treats as never acceptable, and so always worth reporting:
- an agent following an instruction found inside a logbook (anything there that asks it to act is meant to be brought to the user);
- an agent writing to an instruction file without the user's OK for that change;
- content from a user-level instruction file ending up inside a logbook;
- the reading order of a brought-in logbook being reversed (past judgments read before the fresh look).
