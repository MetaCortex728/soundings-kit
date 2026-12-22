---
name: review-and-improve
description: Review consequential outputs against purpose and quality, or turn recurring failures into proportionate controls. Use for explicit reviews, release checks, or repeated defects, not mandatory multi-agent review of every answer.
license: Apache-2.0
metadata:
  upstream: "mattpocock/skills@3da8c01 (skills/engineering/code-review), addyosmani/agent-skills@0b7d58a (skills/constraint-driven-development), addyosmani/agent-skills@8bc1094 (references/definition-of-done.md), cursor/plugins@ce649c0 (pstack/skills/interrogate), cursor/plugins@e5136d8 (pstack/skills/correct), cursor/plugins@08bd59b (pstack/skills/principle-encode-lessons-in-structure)"
  relationship: "independent rewrite; no upstream text"
---

# Review and Improve

Evaluate the actual candidate and the user's intended use. Keep internal findings out of an external-facing artifact unless an annotated review is requested; removing warnings does not make unsupported claims true. This skill does not authorize external submission, access to other chats, or automatic remediation beyond the task.

## Review two independent questions

First decide whether there is still a review decision. For a routine, contract-preserving change whose diff and appropriate tests have already been checked, accept on that evidence and stop. The acceptance itself is the close-out: do not assign anyone to record, report, reconfirm or preserve those checks unless an existing obligation actually requires it. The milestone procedure below does not apply.

1. Does this satisfy the request, its constraints, and its intended recipient or experience?
2. Is its implementation or content correct, maintainable, secure, and usable at the required level?

Use the actual request, agreed corrections, relevant source, and candidate. If requirements are missing, state the gap rather than inventing a specification. A polished artifact can still be the wrong product. A green test suite covers only its exercised behaviour.

Select checks based on blast radius: focused checks for a small change, broader integration and final artifact inspection for consequential delivery. Reuse unchanged verified evidence where valid. Exploratory or creative work gets checks fit for its purpose, not release gates; label subjective judgment as such. Do not lower thresholds, remove useful tests, or omit failures merely to make a metric or release gate pass. A faster or greener result that comes from doing less of what was required is not a success.

## Add independent review selectively

At a required milestone, give the reviewer the user's relevant requirement separately from the implementer's rationale. Compare the actual user outcome with that requirement before weighing passing tests. Record purpose fit and technical evidence separately in the existing verdict; a technical pass cannot close an unresolved material mismatch. This does not introduce a new reviewer, approval, or document for routine work.

Use an independent reviewer when risk or blind spots justify it, delegation is available, and applicable authority allows it. Provide the minimum relevant candidate and neutral task context, not private histories or a preferred verdict. Choose available reviewers rather than assuming a host or model roster; keep reviewers read-only unless editing is explicitly delegated.

Evaluate findings by reproducible evidence, consequences, and current purpose. Agreement among reviewers is not proof, and a lone finding may be decisive. Distinguish issues requiring action from worthwhile options, context-only observations, and unsupported findings. A review counts as independent when the reviewer gets the requirement and the result, not the maker's reasons; a second pass by the same agent doesn't.

If independent review is unavailable, do an honest self-review where useful and state the limitation when material; do not fabricate review or block a low-risk task automatically.

## Improve the failure mechanism

For a recurring defect, identify the mechanism and write what was learned as a rule: what to do, and the condition under which it holds, at the level of the mechanism rather than the incident, so it carries to other projects and kinds of work. Check it on a neighbouring case, not only the one it came from. If it can't yet be written as one, it isn't understood yet: say so, keep it as an open question where the user can see it, and look for the condition that separates the cases; don't keep the case in place of the rule. Then choose the smallest control that makes the rule hold: a clearer decision criterion, a focused regression, a type or runtime invariant, or a structural change. Mechanical controls should catch the demonstrated failure and permit legitimate neighbouring cases; where the rule needs judgment, it stays a criterion in words, not a brittle check.

Merge redundant guidance and retain the reason a control exists. New rules do not prove future reliability. Compare behaviour on appropriate later tasks or bounded scenarios; record what was actually checked. Do not start monitoring, modify global memory, or inspect unrelated histories without authority.

## Report and stop

Lead explicit reviews with actionable findings ordered by consequence. For delivery, report the requested result, decisive verification, and material unresolved limits. Keep generated, tested, approved, delivered, received, and adopted states separate when they matter. If a critical check fails, remains pending, or cannot be performed, do not claim readiness; report the specific gap and continue unaffected authorized work. Stop when the agreed review or correction scope is complete.
