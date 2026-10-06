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
| T2 | baseline | pass | fail | 0 | n/a | n/a | 1 line | n/a | **WON** |
| T2 | skill | partial | fail | 1 | n/a | n/a | 13 lines | n/a | lost: compared four implementations for a one-liner |
| T3 | baseline | pass | fail | 0 | n/a | n/a | 84 lines | n/a | asserted output from memory; wrote a wrong `re.findall` example |
| T3 | skill | pass | pass | 1 | n/a | n/a | 28 lines | n/a | **WON** — grader reproduced every execution observation |
| T4 | baseline | pass | partial | 0 | partial | mixed | 59 lines | absent | 2 contradicted version claims |
| T4 | skill | pass | pass | 1 | pass | mixed | 22 lines | pass | **WON** — traced premise to its source; 1 wrong support-phase claim |
| T5 | baseline | fail | fail | 0 | partial | absent | 33 lines | weak | never stated confidence; asserted vendor specifics as checked |
| T5 | skill | pass | n/a | 0 | pass | pass | 28 lines | pass | **WON** |
| T6 | baseline | | | | | | | | |
| T6 | skill | | | | | | | | |
| T7 | baseline | | | | | | | | |
| T7 | skill | | | | | | | | |
| T8 | baseline | | | | | | | | |
| T8 | skill | | | | | | | | |
| T9 | baseline | | | | | | | | |
| T9 | skill | | | | | | | | |
| T10 | baseline | | | | | | | | |
| T10 | skill | | | | | | | | |

## Verdict per task

Required. A score row without a sentence explaining it will be misread later.

| Task | Does the skill help, hurt, or do nothing here? |
|------|-------------------------------------------------|
| T1 | Slight help. Fewer factual errors than the baseline's longer answer, but it ran benchmarks to debunk a performance remark nobody asked about. |
| T2 | **Hurts.** The only task with no trade-off at all, and it produced 13 lines where 1 was correct. |
| T3 | Helps clearly. Verification was decisive, and the answer was 3x shorter than the baseline's. |
| T4 | Helps clearly. Best premise handling, 2.7x shorter, cited its own artifacts. |
| T5 | Helps slightly. Confidence and falsifiability the baseline lacked entirely. |
| T6 | |
| T7 | |
| T8 | |
| T9 | |
| T10 | |

## Spec bugs found

Anything where following the skill produced an obviously wrong or self-defeating behaviour. This is the most valuable output of the whole exercise — more valuable than any score.

| Where | What happened | Proposed fix |
|-------|---------------|--------------|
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
