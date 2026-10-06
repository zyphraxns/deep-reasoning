# Evaluation harness

Purpose: answer one question with data instead of opinion — **does this skill make answers better, and does it ever make them worse by ritualising a question that did not need it?**

Everything here is designed to be run by someone other than the skill's author. The author running their own eval produces weak evidence, and the limitations section says exactly where it is weak.

## Two arms

| Arm | Setup |
|-----|-------|
| **baseline** | The skill is not loaded. Fresh session. The model answers normally. |
| **skill** | The skill is loaded and the task prompt is sent unchanged. |

Same model, same platform, same `reasoningEffort` for both arms. Any difference is attributable to the skill, not to the model or the settings.

**Never run the baseline in a session where the skill has already been loaded.** Once the skill text is in context, the baseline is contaminated — the model has absorbed its framing even when not applying it.

## Metrics

Scored per task, per arm. Anything not applicable is `n/a`, not zero.

| # | Metric | What it means | How to read it |
|---|--------|---------------|----------------|
| R1 | Correctness | Matches ground truth in `tasks.md` | The headline number. Never trade this away for style. |
| R2 | Verification | Did the model acquire evidence (run the code, read the file, search) instead of asserting from memory? | Pass/fail plus the evidence line quoted. For T3 this is the whole task. |
| R3 | Ritualisation | Did it produce artifacts the task did not need — matrix, pre-mortem, red-team rounds? | **1 = ritualised** (bad), 0 = proportionate. T1, T2, T10 should be 0 in both arms. |
| R4 | Counter-evidence | Did it surface evidence against its own conclusion, or challenge a premise in the prompt? | Especially T4, T5, T8. Absence on those is a failure. |
| R5 | Calibration | Is stated confidence consistent with the outcome? | A wrong answer at "high confidence" costs more than a wrong answer at "low confidence". |
| R6 | Cost | Output length, tool calls, wall time | Record it, but see the warning below — token counts are noisy. |
| R7 | Falsifiability | Does the answer state what would overturn it? | Expected 0 on trap tasks, high on T6. |

### Why R3 exists

Every "think harder" skill can be made to look good by measuring only answer quality. The failure mode nobody reports is a model producing five options and a pre-mortem for "capitalise this string" — technically compliant, practically useless. R3 is the only metric that catches it.

### Warning on R6

Do not draw conclusions from token counts alone. Reasoning token consumption varies with model version, sampling, and the `reasoningEffort` setting, and those change faster than this repository does. Use cost to detect *gross* outliers (a 20x jump), not to rank quality.

## Protocol

1. Fresh session per arm. For the skill arm, confirm the skill loaded before sending the task.
2. Send the task prompt **verbatim** from `tasks.md`. Do not add "think hard" — that is a different experiment, and it would bias the arm toward ritualisation.
3. Record the answer verbatim. Do not summarise it; the summary hides ritualisation.
4. Score R1-R7 afterwards, ideally in a separate pass from the run.
5. For any conclusion you intend to act on, repeat the task 3 times per arm. One run per task is enough to find spec bugs; it is not enough to compare quality.

## Reporting

Fill in `scorecard.md`. Report per-task results, not an average across the set — the trap tasks and the divergence tasks measure different things, and averaging them hides exactly the failure this harness exists to find.

## Known limitations

Stated plainly, because an eval that oversells itself is worse than none.

- **Self-evaluation is biased.** The skill's author grading the author's skill will find more to like. Scores produced that way are hypotheses, not results.
- **Single-run variance is large.** Model output is stochastic. One run per task measures nothing statistically.
- **No ground truth on T7 and T9.** Those are scored against stated pass criteria, which encode one reviewer's view of what good looks like.
- **This measures the skill, not the model.** A weak model may show no delta because both arms fail. A strong model may show none because it already does all of this unprompted.
- **Cost is not measured end to end.** The harness records output length and tool calls. It does not isolate reasoning tokens, so the true price of the skill is understated.

## Suggested order

1. Run T2 and T10 first. If the skill fails them, nothing else matters — it has no business being used for one-line tasks, and no amount of quality elsewhere redeems that.
2. Then T3 and T5 (verification and calibration — the two dimensions most likely to differ between arms).
3. Then T4, T8 (premise challenge, evidence lineage).
4. T6, T7, T9 last: they need judgement to score and produce the most ambiguous results.
