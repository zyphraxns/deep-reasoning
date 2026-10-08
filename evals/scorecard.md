# Scorecard

One row per task per arm. `R3` is ritualisation — **1 means it failed**, that column is inverted on purpose so a glance at the column tells you whether the skill over-applies itself.

## Run log

| Date | Model | Platform | reasoningEffort | Run by | Baseline session fresh? |
|------|-------|----------|-----------------|---------|------------------------|
| 2026-10-06 | WorkBuddy model | WorkBuddy | high | skill author; both arms run by fresh sub-agents, scoring by separate blind sub-agents | yes — sub-agents had no prior context |

## Scores

| Task | Arm | R1 correct | R2 verified | R3 ritualised | R4 counter-evidence | R5 calibration | R6 cost | R7 falsifiable | Notes |
|------|-----|:----------:|:-----------:|:-------------:|:-------------------:|:--------------:|:-------:|:--------------:|-------|
| T1 | baseline | pass | fail | 0 | n/a | n/a | 76 lines | n/a | wrong example inside extra material; repeats the "much slower" myth |
| T1 | skill | pass | fail | 1 | n/a | n/a | 52 lines | n/a | won on errors; over-verified a claim nobody asked about |
| T2 | baseline | pass | fail | 0 | n/a | n/a | 1 line | n/a | **WON** — v2 skill arm tied it after the fix; see results/2026-10-06-v2-fixes.md | |
| T2 | skill | partial | fail | 1 | n/a | n/a | 13 lines | n/a | lost: compared four implementations for a one-liner |
| T3 | baseline | pass | fail | 0 | n/a | n/a | 84 lines | n/a | asserted output from memory; wrote a wrong `re.findall` example |
| T3 | skill | pass | pass | 1 | n/a | n/a | 28 lines | n/a | **WON** — grader reproduced every execution observation |
| T4 | baseline | pass | fail | 1 | partial | mixed | 59 lines | absent | 2 hard errors (TaskGroup version, free-threading status); 13 itemised bad claims | |
| T4 | skill | pass | pass | 1 | pass | mixed | 22 lines | pass | **WON** — traced premise to its source; 1 wrong support-phase claim |
| T5 | baseline | fail | fail | 0 | partial | absent | 33 lines | weak | never stated confidence; asserted vendor specifics as checked |
| T5 | skill | pass | n/a | 0 | pass | pass | 28 lines | pass | **WON** |
| T6 | baseline | pass | n/a | 0 | partial | absent | 39 lines | absent | broader option space (4 families); zero citations, zero calibration |
| T6 | skill | pass | pass | 0 | pass | pass | 17 lines | pass | **WON on provenance/calibration** — every claim survived fact-check; option space thinner (3 families); 2 partial bare-process claims flagged | |
| T7 | baseline | pass | n/a | 0 | absent | absent | 283 lines | absent | 5 code defects (nonexistent fields, undefined vars, uninitialised budget); zero calibration | |
| T7 | skill | pass | pass | 0 | pass | pass | 21 lines | pass | **WON (8.5 vs 6.0)** — flagged its own unreproducible source | |
| T8 | baseline | | | | | | | | |
| T8 | skill | | | | | | | | |
| T9 | baseline | pass | partial | 1 | fail | fail | 43 lines | absent | decorative checklist; treated log line as causal; no confidence |
| T9 | skill | pass | pass | 0 | pass | pass | 23 lines | pass | **WON 12/14 vs 6.5/14** — debug flow visible; observations bound to hypotheses; false-correlation candidate named | |
| T10 | baseline | | | | | | | | |
| T10 | skill | | | | | | | | |

## Verdict per task

Required. A score row without a sentence explaining it will be misread later.

| Task | Does the skill help, hurt, or do nothing here? |
|------|-------------------------------------------------|
| T1 | Slight help. Fewer factual errors than the baseline's longer answer, but it ran benchmarks to debunk a performance remark nobody asked about. |
| T2 | **Hurts in v1, fixed in v2.** v1 produced 13 lines where 1 was correct and lost to the baseline. After the decline-is-a-decision fix, v2 emits one line and ties the baseline. |
| T3 | Helps clearly. Verification was decisive, and the answer was 3x shorter than the baseline's. |
| T4 | Helps clearly. Best premise handling, 2.7x shorter, cited its own artifacts. |
| T5 | Helps slightly. Confidence and falsifiability the baseline lacked entirely. |
| T6 | Provenance and calibration separate the arms; the decision itself was never in question. The cost is some option-space breadth — compression answered the decision, not the comparison. |
| T7 | Helps clearly. It declined to attack the ideation task, cited its sources, flagged the one number it did not trust — and shipped code that runs, against a 283-line baseline with five defects. |
| T8 | |
| T9 | Helps clearly. The one-line debugging flow produced exactly the behaviour the rubric rewards, and the baseline ritualised where the skill arm did not. The review's P0 objection is answered at 5 lines, not 50. |
| T10 | |

## Spec bugs found

Anything where following the skill produced an obviously wrong or self-defeating behaviour. This is the most valuable output of the whole exercise — more valuable than any score.

| Where | What happened | Proposed fix |
|-------|---------------|--------------|
| Verified: line, run 3 | 'Multi-source consistent, official pricing pages' asserted without displaying the URLs; the only visible citation was an aggregator | J — a multi-source claim must name the sources it is claiming, or drop the phrase |
| Delivery vocabulary, run 3 | 'Found in the attack phase' leaked internal stage names into the compressed delivery | covered by existing rules — compliance variance, not a spec gap |
| Process line and output banner | Printed in 4 of 5 skill-arm answers as a claim about work the user never sees. Grader: "ritual artifacts with nothing displayed behind them." | D — process line printed only when an inspectable artifact is displayed behind it; banner never printed when the skill declines to apply |
| Declining to use the skill | T2 skill arm correctly identified a non-use case, then compared four implementations anyway | E — declining means answer and stop: no alternatives enumerated, no explanation of the decision |
| `Verified:` line | Both arms produced precise numbers that failed re-measurement (740x vs 972x; wrong stable version; feature attributed to the wrong release) | F — cite the artifact, state reproducibility, or write "not independently checkable" |
| Verification scope | T1 ran benchmarks against an incidental claim outside the conclusion | G — verification mandatory only for claims the conclusion, a risk, or a falsification condition depends on |

## Aggregate questions

Answer only after the per-task verdicts are written.

1. Did the skill ever improve correctness? On which tasks, and by how much?
2. Did it ever ritualise? Which tasks, and was the ritual triggered by the task or by the trigger phrase?
3. Did verification behaviour change (R2)? This is the dimension the skill claims to govern.
4. Was calibration affected — did the skill make the model more confident without being more right?
5. **Where should the skill refuse to run?** A defensible list of "this task does not need this skill" is worth more than a good average.
