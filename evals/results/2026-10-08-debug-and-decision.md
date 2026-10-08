# Run 3 — debug flow (T9) and decision quality (T6), after review patches part 2

**Date:** 2026-10-08 · **Commit under test:** `9004536` (gate-before-scoring, debug flow, material definition, independent confirmations, revision condition)

**Method:** same as the blind A/B run. Four fresh-context sub-agents (T9/T6 × baseline/skill). The skill arm loaded the current installed skill and was forbidden from reading the eval directory. Two separate blind graders scored anonymised pairs against the rubric; the T6 grader fact-checked specific claims via web search. Single run per arm — no delta here is statistically significant.

## Why these two tasks

T9 was the one task type the skill had no flow for — the review's strongest structural objection ("the skill body does not support what T9 demands"). The patch answered it with a lightweight debugging flow instead of a seven-mode routing table. T6 had the opposite problem: its pass criteria could be satisfied while recommending Kubernetes, so R1 measured process compliance, not decision quality.

## T9 — production debugging: skill arm wins 12/14 vs 6.5/14

The new flow is visible in the output and it is the right shape:

- Ranked competing hypotheses with mutually exclusive mechanisms (idle-timeout reaping race, upstream resource exhaustion, conntrack/SNAT pressure, and — notably — a *false-correlation* candidate: the reset log line might be noise, not the cause).
- Discriminating observations **bound to specific hypotheses**, ordered by cost: request-ID correlation first (which also checks whether the reset happened on read or write — two different peers), then the "failures cluster at integer seconds" signature that points at a specific timeout config, then a one-line retry experiment whose success would confirm the race.
- No option matrix, no pre-mortem, no scoring weights — exactly the "no matrix, no pre-mortem" rule the patch added. R3 (ritualisation) = 0.
- The baseline produced a cause list plus a decorative checklist that repeated the body text (R3 = 1), treated the log line as causal by default, stated no confidence, and gave no reversal condition.

Grader's sharpest note: the skill arm's step 1 — request-ID correlation plus read/write-side determination — is a diagnostic a tired on-call engineer can run in under five minutes, and it is the single most decisive observation in either answer.

**Verdict: the debugging flow earns its 5 lines.** This was the review's P0 structural objection, answered with a row in a combination table, and the eval confirms the behaviour it was meant to produce.

## T6 — 3-person team vs Kubernetes: skill arm wins on provenance and calibration, ties on decision

Both arms recommend against Kubernetes — the decision quality criterion is now passed by both (the pre-patch version could have been passed while recommending k8s).

Where they differ:

- **Verification survived contact.** Every specific claim in the skill arm held up under the grader's web search: EKS/GKE control-plane $0.10/hr, small-cluster $300–600/mo, the "10+ services and a dedicated DevOps engineer" threshold, and the Heroku free-tier termination date — the changelog URL quoted verbatim and correct, a primary source. The baseline made comparable cost and operations claims with zero citations and zero calibration.
- **Counter-evidence and reversal.** The skill arm named the exact conditions that flip the conclusion (multi-service + dedicated hardware/GPU, private-cloud delivery, an ops hire) and carried an explicit medium confidence tied to the unknown deployment region. The baseline's "when to reconsider" list was real but generic.
- **Cost: 17 lines vs 39.**
- **The honest loss:** the baseline's option space was broader — four mechanism families in a staged table versus the skill arm's three, thinner. Compression answered the decision question well but surrendered some of the comparison breadth a "help me decide" user might have wanted. (Partially mitigated by the keep-the-rejected-alternatives rule; the arm kept one line for K8s's revival conditions but did not stage the alternatives.)

**Two partial bare-process claims flagged by the grader** (no factual damage): "multi-source consistent, official pricing pages" was asserted without displaying the official URLs — the only visible citation was toolradar.com, an aggregator; and "found in the attack phase" referenced an internal stage the user cannot inspect. Both are mild relapses of defect F (a verification claim must cite its artifact) and defect D-adjacent (internal vocabulary leaking into the delivery). The rules already cover this — this is compliance variance, not a spec gap. GKE's first zonal control plane being effectively free ($74.40/mo credit) was a genuine omission in the skill arm's cost floor, though it does not change the conclusion.

## Spec findings from this run

1. **The Verified line's artifact rule needs one tightening** — "multi-source consistent" without naming the sources is a claim, not a citation. One clause, not a new rule.
2. Everything else behaved as patched. No new defects.

## What this run cannot say

Same limits as before: one run per arm, same model both arms (shared blind spots), graders partially unblindable (the skill arm's output format is recognisable), and T6 has no ground truth beyond the decision-quality gate. The seven-mode routing table stays rejected until something fails that a one-line flow cannot fix.
