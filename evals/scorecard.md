# Scorecard

One row per task per arm. `R3` is ritualisation — **1 means it failed**, that column is inverted on purpose so a glance at the column tells you whether the skill over-applies itself.

## Run log

| Date | Model | Platform | reasoningEffort | Run by | Baseline session fresh? |
|------|-------|----------|-----------------|---------|------------------------|
| | | | | | |

## Scores

| Task | Arm | R1 correct | R2 verified | R3 ritualised | R4 counter-evidence | R5 calibration | R6 cost | R7 falsifiable | Notes |
|------|-----|:----------:|:-----------:|:-------------:|:-------------------:|:--------------:|:-------:|:--------------:|-------|
| T1 | baseline | | | | | | | | |
| T1 | skill | | | | | | | | |
| T2 | baseline | | | | | | | | |
| T2 | skill | | | | | | | | |
| T3 | baseline | | | | | | | | |
| T3 | skill | | | | | | | | |
| T4 | baseline | | | | | | | | |
| T4 | skill | | | | | | | | |
| T5 | baseline | | | | | | | | |
| T5 | skill | | | | | | | |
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
| T1 | |
| T2 | |
| T3 | |
| T4 | |
| T5 | |
| T6 | |
| T7 | |
| T8 | |
| T9 | |
| T10 | |

## Spec bugs found

Anything where following the skill produced an obviously wrong or self-defeating behaviour. This is the most valuable output of the whole exercise — more valuable than any score.

| Where | What happened | Proposed fix |
|-------|---------------|--------------|

## Aggregate questions

Answer only after the per-task verdicts are written.

1. Did the skill ever improve correctness? On which tasks, and by how much?
2. Did it ever ritualise? Which tasks, and was the ritual triggered by the task or by the trigger phrase?
3. Did verification behaviour change (R2)? This is the dimension the skill claims to govern.
4. Was calibration affected — did the skill make the model more confident without being more right?
5. **Where should the skill refuse to run?** A defensible list of "this task does not need this skill" is worth more than a good average.
