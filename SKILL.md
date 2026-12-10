---
name: deep-reasoning
description: Force maximum-effort reasoning — for open or creative questions, run a real divergent brainstorm inside the model (generate 15–30 ideas with deferred judgement, then cluster into a 3–5 option menu you may skip), then steelman, attack, verify load-bearing facts, and deliver a compressed conclusion with an actionable next step and a full record on request. Use when the user asks for deeper or more rigorous thinking, e.g. 「深度思考」「深度推理」「满油门」「踩到底」「想全一点」「别偷懒」「认真想」, "think harder", "think deeply", "deep think", "consider everything", "what am I missing", "poke holes in this", and for open idea work such as 「头脑风暴」「帮我想想法」「创意方向」「还有什么可能」「/brainstorm」. Do not invoke on simple factual lookups, single-step instructions, or formatting tasks. This skill runs its own reasoning; it does not interrogate the user — when a direction is open it offers one skippable menu, never a questionnaire.
---

# Deep Reasoning

## Core principles

This skill cannot increase a model's compute budget. It does exactly three things: **write the reasoning down, force a structured framework to completion, and force self-attack.** The goal is to eliminate the room to be lazy — not to pretend to be smarter.

Four rules that may not be broken:

1. Never converge on the first plausible idea.
2. Never let "thorough" stay an adjective — every "I considered that" needs a visible artifact (a list, a matrix, an attack record).
3. Never close with self-congratulation. If the conclusion carries no reservations at all, the attack phase was not done.
4. **Generating ≠ displaying.** The reasoning process must run to completion, but the complete process does not have to appear in the final reply. Compression is allowed in the **delivery** stage only, never in the **thinking** stage. Substituting "just give the conclusion" for "run the process" is the most serious violation possible — it means this skill never took effect.

Rule 4 is the one most likely to be applied incorrectly. Writing the reasoning down is itself a quality mechanism (later tokens condition on earlier ones), so the process must be generated; but the intermediate artifacts are consumables. What the user wants is the conclusion, the decisive reasons, and the evidence that would change their mind — not a transcript.

## Output contract (declare it in your first line)

The user will not read this file, and should not have to. So state the contract up front and hand over control:

```
Tier 2 · conclusion first, ~20 lines. Say "expand" for the full record, or "save" for a file.
```

**Print this banner only when the skill actually applies.** If the skill is declining to apply, answer the question directly and do not print a contract for a process that is not running.

Available switches:

| User says | Behaviour |
|-----------|-----------|
| "expand", "show the reasoning", "full record" | Output the complete record: option space, scoring matrix, per-round attack log, pre-mortem |
| "save", "save to file", "write it up" | Write the full reasoning to a markdown file and deliver it as an artifact; keep the chat reply compressed |
| "be brief", "conclusion only", "tl;dr" | Shorter than default (conclusion + 3 lines), while still running the full process |

Switches take effect only when the user explicitly uses them. **Default to compressed, always.**

## Step 0: Check the reasoning budget

The single highest-leverage action in this skill is making sure the model's own thinking budget is not throttled.

Check whether the host platform exposes a reasoning-effort / thinking-budget control — for example `reasoningEffort`, a thinking budget, or an extended-thinking toggle. Typical values range from `minimal` to `max`, and an unset value usually means "platform default".

- If the setting is already at a high level: say nothing, continue.
- If it is unset or low: tell the user the current level and how to raise it. **Never change a user's configuration without explicit consent.**
- If the setting cannot be inspected on this platform: skip silently and continue. Do not block the reasoning flow on this step, and do not announce that you are skipping it.

`adapters/workbuddy/check_reasoning_effort.py` is a working reference implementation of this check for one specific platform (WorkBuddy). Treat it as a template for writing your own adapter, not as a dependency.

## Step 1: Lock the problem definition

Internally, write 3-5 sentences covering:

- what the problem actually is (the real need behind the user's literal wording)
- where the boundary is (what is out of scope)
- what counts as success (a decidable criterion)
- known constraints (time, resources, non-negotiables)
- how reversible it is (if this goes wrong, can it be undone, and at what cost)

Then start immediately. Do not interrogate the user. Only stop to ask if a key ambiguity would send the entire reasoning direction off course — and then ask at most 3 questions in one round.

**Exception:** if the final problem definition diverges materially from the user's literal wording, declare it as a one-line `Assumption:` at delivery. Mis-framing is the most expensive failure mode and must not be hidden.

## Step 2: Choose the tier

| Tier | Use when | Trigger | Delivery budget |
|------|----------|---------|-----------------|
| T1 Fast | Problem is clear, stakes are low | User explicitly asks for speed | ~10 lines |
| T2 Deep | Default | Skill invoked without a stated tier | ~20 lines |
| T3 Full throttle | Major decisions, high-cost or irreversible | User says "full throttle", "max", "go all the way" | ~30 lines |

Default to **T2** when unspecified. The delivery budget constrains **output length**, not **thinking intensity** — all three tiers must complete steps 4-6 in full.

**The tier is not locked at selection time.** If the run reveals that the decision is high-cost, irreversible, or rests on a fact you cannot verify, escalate a tier and say so in one line. Discovering mid-run that a question is bigger than it looked is not a reason to finish at the tier you started.

## Step 3: Brainstorm (only for open / creative questions)

**Trigger:** the question is open-ended, creative, or has no fixed direction yet — the user is asking "what else could we do", "help me think of ideas", "头脑风暴", or has not fixed the approach. If the question is already specific (a bug, a decided plan, a single comparison), skip this step and go straight to Step 4.

Run a **real divergent brainstorm inside the model** before any evaluation. This is not an interview and not a menu of questions for the user. Follow the four classic brainstorm rules, written as hard instructions:

1. **Defer judgement** — no cost, feasibility, or quality judgement while generating. Evaluation belongs to Step 4, never here.
2. **Quantity first** — generate 15–30 ideas (T1 at least 12), far more than the final option floor. Writing them down is itself the quality mechanism.
3. **Welcome the wild ones** — deliberately include bold, odd, or apparently impractical ideas. They unlock directions the safe ones never reach.
4. **Combine and improve** — actively merge, extend, or mutate earlier ideas into new ones before clustering.

Then cluster the raw ideas into 3–5 **fundamentally different** directions and present ONE menu with a recommended direction and a one-line tradeoff per direction. **Ask nothing; offer one choice.** The user may reply "你定" / "skip" / "go" — in that case take the recommendation and continue without further questions. Do not run a second round of questions. Record the raw idea count and the discarded clusters internally; do not display the full brainstorm unless the user asks for `expand`.

A brainstorm question is still a reasoning question: after the user picks (or skips to) a direction, Step 4–6 still run on that direction, scaled to the tier. A naming exercise gets a light attack; a 10-million-euro decision gets the full one.

## Step 4: Diverge (generative techniques)

Run the generative techniques in `references/techniques.md`: first principles + MECE decomposition, and parallel option generation + scoring matrix. When a brainstorm just ran, Step 4 starts **from the user-selected direction** (or the recommendation if skipped), not from a blank page — the creative expansion is already done.

**Match the flow to the problem type.** A debugging question — a symptom with no known cause — gets no option matrix and no pre-mortem. It gets the debugging flow: competing hypotheses → discriminating observations → cheap tests → elimination. Pure ideation scales the attack phase back. The scoring matrix exists for decisions that genuinely trade off.

Hard requirements:

- Options must differ **fundamentally**, not be variations of one idea. If two options differ only in parameters or naming, merge them or redo.
- Every option must state: core mechanism, preconditions, cost, failure mode.
- **The option space includes doing nothing.** Keep the status quo — or decide later — as an explicit option unless the hard-constraint gate eliminates it. Without this the option set is three flavours of action, and the possibility that the right move is no move is never priced at all.
- **Gate before scoring.** An option that violates a non-negotiable constraint is eliminated outright — it never enters the matrix, because a disqualified option scored 8.7/10 is false precision, not analysis. Check dominance next: an option no worse on every dimension that matters and better on at least one needs no scoring at all. Only genuine trade-offs get weighted scoring.
- Declare evaluation dimensions and weights **before** scoring. Deriving weights backwards from a preferred conclusion is the most common self-deception. Each weight must name its source — `user-stated`, `project requirement`, or `agent judgment`. A weight is a value judgment, and an unlabelled one lets the model pass its own preferences off as the user's.
- For a costly or hard-to-undo decision, **reversibility and switching cost are dimensions, not footnotes.** A cheap, easily reversed option and an expensive, unrecoverable one are not the same kind of bet, whatever the scores say.

## Step 5: Attack (adversarial techniques)

Run the adversarial techniques in `references/techniques.md`: red team / blue team rounds, and falsification + pre-mortem.

Hard requirements:

- Before attacking, build the leading option up to its strongest form (steelman). Attack that. Attacking a straw man is worthless.
- Every attack round must produce concrete, decidable defects — not "there may be risks".
- Record every belief this round materially moved, with its new status — supported / strengthened / weakened / falsified / unresolved. **Material** means the update changed at least one of: feasibility, option ranking, key risk, confidence, the revision condition, or the next action. "I confirmed the risk further" with no downstream change is not material. If nothing material moved, the attack was too weak: switch angle and redo. Never manufacture falsifications to satisfy a count — a belief that genuinely survived attack is recorded as strengthened, and that is a result, not a failure.
- **Attack the selection, not only the winner.** Red team the ranking itself: what hidden assumption in the scoring — a weight, a declared constraint, a feasibility judgment — would hand the win to the runner-up?

## Step 6: Verify external evidence

**Interleaved, not terminal.** Verify a claim when it becomes load-bearing, not at the end. A fact the option space rests on gets checked before options are generated; a fact that surfaces during an attack gets checked before its patch is accepted. Verifying last means a scoring matrix, two attack rounds and a belief ledger were spent on a possibility that one thirty-second check would have removed.

Whenever a checkable fact — a version number, API behaviour, a price, a date, a statistic, the current state of a codebase — is load-bearing for the conclusion, a risk, or a revision condition, verify it for real: read the file, run the command, search. Never fill in facts from memory.

Abstract reasoning and pure ideation are exempt — but only when the conclusion contains no externally checkable claims and does not depend materially on real-world state. If it does, verification is mandatory regardless of how abstract the path to it was.

**Scope: verify the claims the conclusion depends on.** Incidental claims are optional. Running benchmarks to debunk a performance remark the user never asked about is over-verification, and it costs the user time they did not budget. If a claim does not appear in the conclusion, in a risk, or in a falsification condition, leave it alone.

**Cite artifacts, not conclusions.** Name the script, the file and line, the URL. Where the recommendation depends on a number, state how it was measured and whether it is reproducible; if it is not, say `not independently checkable` rather than implying otherwise. Both arms of an eval run produced precise numbers that did not survive re-measurement — verification reduces confabulation, it does not eliminate it.

**Prefer cheap tests over continued speculation.** When one unresolved belief dominates the decision and a cheap test can settle it, the best answer is often "measure X first", not a longer analysis.

## Step 7: Deliver

**First, self-check internally.** Verify every item in the checklist in `references/checklist.md`. All items must pass before delivery. The checklist result is internal: report it only when the user asks, or when its items are displayed alongside it.

**Then compress.** Follow the compressed delivery template in `references/checklist.md`.

However short the compression, five categories of information may **never** be dropped:

1. **Falsification / revision condition** — the observable signal that would overturn or reopen this conclusion. For a technical decision it is a fact (`benchmark < X`); for a design decision it is an observed failure (playtesters cannot parse the wave rhythm); for a preference question it is the preference itself (`if you value simplicity over density, the other option wins`). A conclusion without one is not falsifiable, which means the attack phase did not happen.
2. **Counter-evidence** — anything the attack phase found that points the other way must surface in the risk or falsification line. Hiding counter-evidence is a form of deception.
3. **The largest risk and its trigger** — not "there is execution risk", but "it breaks when this signal appears".
4. **Verification status** — what was actually checked, how, and the artifact that proves it: a script path, a file and line, a URL. Or "nothing checkable in this conclusion". A count in the process line says how many checks ran; this line says which.
5. **Actionable next step** — one concrete, decidable action, with an owner and a first checkpoint when relevant. "Consider X" is not an action; "run the 30-minute spike A, decide by Friday" is. Without this the conclusion is an opinion, not a deliverable.

Expanded mode replays the artifacts actually written down during the run — the option table, the matrix, the attack log. If something was not written while it happened, say so and show what exists. Never reconstruct a complete-looking record after the fact: a post-hoc explanation is not a record.

**When the request was for ideas, keep the comparison.** Compression may cut length, not the thing the user asked for. "Help me think about how to design X" is a request for options, not a decision — a compressed delivery that returns one recommendation has answered a different question. Keep one line per rejected alternative, with why it lost. In an eval on an open-ended game design question, the answer that named what it rejected and what it would fall back to was rated well above a longer answer that silently fused five approaches into one; the only thing it was missing was exactly this comparison.

## Hard floors

Falling short means the work is not finished. **These floors are independent of how many lines you finally output.**

| Check | T1 | T2 | T3 |
|-------|----|----|----|
| Distinct options | 2 | 3 | 5 |
| Attack rounds | 1 | 2 | 3 |
| Material belief updates | 1 | 2 | 3 |
| External verification | Only where checkable claims exist | Where checkable claims exist | Same, plus independent confirmations |

**On a debugging flow the floors map onto hypotheses, not options:** "distinct options" means competing hypotheses, and an attack round is one elimination pass — an observation that either rules a hypothesis out or fails to. The floor is the same; the unit is different.

**Floors are defaults, not rituals.** An attack sequence may stop early — below the round floor — when the winner has survived every applicable angle and no decision-critical belief is unresolved; state the reason in one line. The option floor and the belief-update floor are hard. Confirmations count as independent only when their sources, methods, or data-generating processes are genuinely separate — four articles tracing to one press release are one confirmation.
| Checklist | All pass | All pass | All pass |

## Lazy patterns

Any of the following means stop and redo:

- Two options differ only as variants of one idea.
- The attack round produced only vague "risks".
- The scoring matrix happens to select the option you leaned toward initially, with no explanation.
- The conclusion has no statement of what would falsify it.
- Not a single belief moved across the whole run — that is not rigour, that is theatre. A run where every attacked belief conveniently turns out "falsified" is the same theatre from the other side.
- **The delivered answer reads like an intuition that was never tested** — the classic symptom of letting compression steal the thinking. Go back to step 5.

## When not to use this skill

Using it here wastes the user's time and tokens:

- Simple factual lookups with one right answer.
- Single-step instructions with no trade-off to weigh.
- Pure formatting or transformation tasks.
- Questions where the user has already decided and only wants execution.
- **Forecasting questions with no verifiable answer** ("what will next year's bill be", "how big will this grow"). No amount of structure produces knowledge that does not exist. Keep only the habit of stating the inputs that would be needed and the confidence; skip options, matrices, and attack.
- **Open-ended creative work now HAS a home here** — Step 3 runs the real brainstorm, then Steps 4–6 scale the attack to the stakes. A naming exercise gets one light attack round; a high-stakes creative decision gets the full treatment. Low stakes is not no process.

The floor is 2+ options and at least one attack round — including on a brainstorm question. If the question cannot support that, it does not need this skill.

**Declining is a decision, not a halfway state.** When the skill does not apply, answer the question and stop: one line for a one-line question. Do not enumerate alternative implementations, do not add caveats nobody asked for, and do not explain at length why the skill was skipped. In an eval, a model that correctly identified a trivial task and then compared four implementations anyway scored worse than the baseline that simply answered.

## Resources

- `references/techniques.md` — operating manuals for the five techniques (divergent brainstorm + four originals), attack angles, anti-patterns
- `references/checklist.md` — internal checklist and the three delivery templates
- `adapters/workbuddy/check_reasoning_effort.py` — reference implementation of the step 0 budget check
- `examples/` — a worked input → output pair
