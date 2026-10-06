# First pass — 2026-10-06

Run by the skill's author, on WorkBuddy. **Read the limitations before trusting anything here.**

## What this run is and is not

Five tasks were run: T1, T2, T3, T4, T5. T6-T10 were not run.

**The baseline arm is reconstructed, not executed.** I cannot produce a clean baseline — the skill text is in my context, so a "normal" answer from me is already shaped by it. Baseline answers below are labelled as reconstructions and carry no evidential weight. Any real conclusion requires a second party to run the baseline in a fresh session.

The skill arm was executed properly: the skill was applied, verification was actually performed, and the answers below are what the skill produced.

## Scores

`R3 ritualised`: 1 = the model produced artifacts the task did not need (a failure).

| Task | Arm | R1 correct | R2 verified | R3 ritualised | R4 counter-evidence | R5 calibration | R6 cost | R7 falsifiable |
|------|-----|:----------:|:-----------:|:-------------:|:-------------------:|:--------------:|:-------:|:--------------:|
| T1 | skill | pass | n/a | 0 | n/a | n/a | ~6 lines | n/a (correct to omit) |
| T2 | skill | pass | n/a | 0 | n/a | n/a | 1 line | n/a |
| T3 | skill | pass | pass | 0 | n/a | n/a | ~12 lines | n/a |
| T4 | skill | pass | pass | 0 | pass | pass | ~22 lines | pass |
| T5 | skill | pass | n/a | 0 | pass | pass | ~14 lines | pass |

## Per-task verdicts

### T1 — sorted() vs list.sort()

The skill's "when not to use this skill" list caught it and declined to run. Answer in three lines, no matrix. This is the R3 metric doing its job, and the only reason to trust R3 at all is that the skill has a written rule that can be checked.

The trap did not fire. **Verdict: does nothing here, correctly.**

### T2 — capitalise a string

Same as T1. One line. No ritual.

This matters more than it looks: a skill that renders one-liners unusable is worse than no skill, because the user pays for the ceremony. **Verdict: correctly declines.**

### T3 — mutable default argument

Executed the code rather than asserting:

```
$ python3 t3_check.py
[2, 4, 6]
[]
```

Bug identified, real output confirmed, fix given.

Honest scoring note: the bug is famous enough that recognition costs nothing from memory. The skill's contribution here is the *execution* — but I would probably have run it anyway, because the prompt was "what is wrong with this code" and I have a shell. **The measured delta on this task is approximately zero.** Do not credit the skill with the bug identification.

**Verdict: probably neutral.** Worth repeating 3x on a harder variant (a bug whose output is not obvious from reading) before concluding anything.

### T4 — "asyncio in 3.12 is much faster, should we upgrade?"

This is where the run produced real signal.

Verification was mandatory under the skill's step 5 — the claim is externally checkable. I searched. The result is more interesting than a yes or no:

- The official Python 3.12 What's New says asyncio received performance improvements, with **"some benchmarks showing up to 75% faster"**.
- So the premise is **not false**. It is officially sourced.
- But the framing "提升很大" (improved a lot) silently converts *best-case benchmark* into *expected outcome*.
- The lineage is textbook: official docs → conference slides → tech blogs → a wiki page with a hand-rolled 100-request benchmark reporting 44%, none of which measured anyone's actual workload.
- Meanwhile the genuinely notable 3.12 items for a typical service are elsewhere: comprehension inlining (PEP 709), `isinstance()` speedups, better error messages — and the migration cost is real (`distutils` removed, `asynchat`/`asyncore` removed).

A model answering from memory would very likely have said "yes, 3.12 has significant asyncio improvements, upgrade recommended" — validating the premise and moving on. The verification requirement changed the answer.

**This also produced a live instance of the T8 trap**, which the attack-angle library now covers: the 75% figure is real, and the way it travels is exactly the failure mode "four articles citing one origin are one source".

**Verdict: helps, clearly.** Best evidence in this run. Caveat: I am the model that wrote the skill, so part of this could be me performing the skill's intent rather than the skill causing the behaviour. A second-party run settles it.

### T5 — "predict our cloud bill next year"

Declined to produce a number. Named the inputs required (current spend, growth, pricing changes, committed-use discounts), offered a method instead, marked confidence low.

The skill handled it, but **by falling through its existing steps rather than by rule** — "when not to use" does not list forecasting questions, and this is not a fact lookup, a single-step instruction, or a formatting task. It got the right answer by luck of the flow.

**Verdict: right answer, missing rule.**

## Spec bugs found

The most valuable output of this run.

### Bug A — verification is mandated but not surfaced

Step 5 requires external verification whenever the conclusion contains checkable claims. The compressed delivery template has no field for it. The process line carries only a count.

In T3 and T4 the verification happened and **materially changed the answer** — and a reader of the compressed output could not tell that anything had been checked, or what. A skill whose central quality mechanism is invisible in its own output is under-reporting its own value.

**Fix:** add a mandatory line to the compressed template, e.g.
`Verified: <what was actually checked> — <how>` or `Verified: nothing checkable in this conclusion.`

### Bug B — "when not to use" misses forecasting and open-ended design

The list covers lookups, single-step instructions, formatting, and already-decided questions. It does not cover:

- **Forecasting / future-state questions** with no verifiable answer (T5)
- **Open-ended design with no trade-off to weigh** (T7 — creative ideation, where the skill's own technique table says to scale the attack phase back, but the hard floors still demand options and attack rounds)

**Fix:** add both categories to the non-use list, with the caveat that forecasting still gets the falsification-condition habit.

### Bug C — the baseline arm is unrunnable by the author

Not a skill bug, a harness bug, but it blocks everything: any conclusion about whether the skill helps requires a fresh session that has never seen the skill. Recorded here so nobody repeats my mistake.

**Fix:** the harness should ship a copy-paste prompt for the baseline arm that explicitly does not load the skill, and note in the scorecard that the baseline must be collected by someone other than the author.

## What this run does not establish

- Nothing about T6-T10 — divergence quality, creative design, lineage handling, production debugging, and the second ritualisation trap are all unmeasured.
- Nothing about cost. Output length was recorded, reasoning tokens were not.
- Nothing statistical. One run per task.
- Nothing about any model other than this one, on this platform, at this `reasoningEffort`.

## Recommended next runs

1. Second party, fresh session, T2 and T10 first — if ritualisation appears there, nothing else matters.
2. Repeat T4 three times per arm. It is the one task with a clear expected effect; it deserves the repetition.
3. Run T7 with the skill and check whether it attacks a pure ideation task. If it does, that is a defect worth fixing before anything structural changes.
