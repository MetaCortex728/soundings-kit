---
name: scoped-design-and-build
description: Design or implement meaningful changes through bounded alternatives, behaviour-first slices, and appropriate prototype evidence. Use when architecture or uncertain behaviour matters, not for mechanical edits or unsolicited redesign.
license: Apache-2.0
metadata:
  upstream: "mattpocock/skills@3216582 (skills/engineering/codebase-design), mattpocock/skills@3f59913 (skills/engineering/tdd), addyosmani/agent-skills@50f1dbc (skills/test-driven-development), cursor/plugins@00b14f1 (pstack/skills/architect)"
  relationship: "independent rewrite; no upstream text"
---

# Scoped Design and Build

Produce the requested design, experiment, or usable change. Keep those deliverables distinct. Each action a design recommends (building, buying, publishing) waits until the user asks for that action; a comparison asks only for the comparison. Within an authorized build, ordinary reversible implementation choices do not need repeated approval.

## Ground the design

Inspect the existing behaviour, interfaces, constraints, tests, and rationale in scope. Name the meaningful caller or user behaviour first. Sketch data shapes, interfaces, examples, or an experience sequence only where they resolve uncertainty; do not require a formal specification for a small change.

For a consequential uncertain design choice, compare genuinely different approaches. Avoid a fixed number of alternatives, mandatory multiple agents, or redesigning settled choices without evidence. Judge caller burden, failure behaviour, maintainability, and user benefit, not merely line counts.

Smallest understandable solution means low total complexity, not minimum diff at any cost. Repeated workarounds can justify considering a deeper structural change, but do not authorize expansion beyond the agreed scope. Preserve unrelated work and existing contracts unless their change is authorized.

## Select the cheapest useful feedback

- For behavioural uncertainty, use a small vertical slice that a test or user can exercise. A simulated source can qualify the receiver contract, not delivery by the actual source. Leave that claim open rather than broadening runtime restrictions.
- For a design question, use a sketch or isolated prototype sufficient to discriminate alternatives. Keep prototype scaffolding out of a deliverable claimed ready for use.
- For game feel or other subjective goals, combine observable behaviour with a usable comparison and user feedback; a numerical proxy does not settle the experience.
- When tooling is missing, choose an equivalent available method or name the unresolved check. Do not invent tool access or install dependencies silently to satisfy an imported workflow.

## Build and verify, when authorized

Confirm the important acceptance behaviours from the request and evidence, without making the user approve every test. For executable changes, prefer one behaviour-sensitive failing check, a minimal implementation, then a proportionate cleanup and regression pass. The failure must concern the intended behaviour, not an unrelated setup error. Use independent expected outcomes; avoid tests that repeat the production calculation or only assert internal calls.

Mock external boundaries when needed to control side effects or nondeterminism; retain meaningful integration evidence. If a claim depends on a failure crossing a specific boundary, verify it at that boundary in a disposable environment, or state precisely what the simulated test did and did not establish. Discover the repository's real commands instead of assuming a package manager or test framework. For hardware or non-code work, use an appropriate observation or experiment instead of forcing unit-test terminology.

## Finish at the agreed boundary

If a new condition accepts or rejects a whole class, check a neighbouring case that separates the intended boundary from the proposed shortcut. Derive the expected outcome from the request, not the new branch. Put permission checks before the first operation they govern: if receiving data is forbidden, check before requesting or reading it, not just before saving it. Evidence about a later effect cannot prove an earlier action did not occur. Reuse existing evidence if it already makes that distinction; ordinary refactors need no new ceremony.

Verify the exact result in its intended use, separate tested behaviour from deployment or user acceptance, and report remaining material gaps. Stop a design-only task with the requested design. If repeated evidence invalidates the approach, explain the conflict and revise within authority or ask about a consequential expansion. Do not auto-commit, publish, or deploy because an upstream skill does so.
