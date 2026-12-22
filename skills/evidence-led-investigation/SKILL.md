---
name: evidence-led-investigation
description: Diagnose failures, test causal explanations, or evaluate performance claims with proportionate evidence and meaningful measurements. Use for debugging, engineering experiments, or uncertain causal claims, not ordinary factual lookup.
license: Apache-2.0
metadata:
  upstream: "mattpocock/skills@f3fc563 (skills/engineering/diagnosing-bugs), addyosmani/agent-skills@60b218f (skills/debugging-and-error-recovery), cursor/plugins@00b14f1 (pstack/skills/benchmark-checklist)"
  relationship: "independent rewrite; no upstream text"
---

# Evidence-Led Investigation

Resolve the specific uncertainty that matters to the user's purpose. Investigation does not itself authorize modification, private-data access, hardware changes, or external test traffic. Use current task authority and available tools.

## Establish the signal

Separate the reported symptom, observed behaviour, competing explanations, and missing evidence. Inspect the relevant source, configuration, or primary material. Seek a short feedback loop sensitive to the actual symptom: replay, focused test, controlled sample, instrument reading, or a bounded observation.

An inability to reproduce is a limitation, not a disproof. Hypotheses may guide how to reproduce; a cause counts as confirmed only by a probe that would have come out differently if it were wrong. When direct observation is unavailable, inspect permitted evidence and report bounded inferences without claiming a successful test. The method scales down: an everyday question may need one small permitted observation or a public source, not a benchmark or a dashboard.

## Choose the next probe

- Prefer a probe that distinguishes plausible explanations over one that merely produces more logs. Change one meaningful variable when feasible; record interacting changes when isolation is impossible.
- Match the tool to the evidence: code or logs for state transitions, traces for time distribution, hardware measurements for physical behaviour, user observation for experience, and primary sources for documented limits. Real-device behaviour is established by measuring on the device; a local simulation shows how the code behaves in the simulation.
- Keep instrumentation narrow, avoid secrets, and preserve enough evidence to explain a correction. Do not leave high-volume or sensitive logging enabled unnecessarily.
- If the probe changes state, sends data, spends money, or uses another person's context, check the applicable authorization first. Use synthetic inputs when they can answer the question without those effects.

## Measure the user's outcome

Define start, end, units, workload, correctness checks, and important constraints before interpreting a metric. Separate queueing, dispatch, acknowledgement, actual receipt, and usable output when relevant. Do not substitute fast acknowledgement for successful delivery or partial output for completion.

Compare equivalent workloads and environments, account for errors, caching and duplicates, and confirm that real work occurred inside the timed interval. Use repeat trials when a comparison warrants them, with representative centre and spread. One observation is not a stable bound; inconclusive is a valid result. No fixed trial count applies to every task.

## Stop, repair, or escalate

Use the user's time/effort budget and the value of another probe. Stop when the requested question is answered, the improvement is sufficient, or further work needs a meaningful decision or unavailable evidence. Do not weaken correctness or privacy to improve a metric.

When repair is authorized, preserve a symptom-sensitive regression check, make the supported change, and retest the original scenario and affected neighbours. Otherwise return findings and options without applying them. Report what the evidence does and does not establish, including remaining uncertainty.
