# Operating manual for the five techniques

Divergent brainstorming answers "how many directions could exist before we judge any of them"; generative techniques answer "what else could be true and how do they compare"; adversarial techniques answer "does it survive contact". Doing only one family always produces a half-finished result.

---

## Divergent: Real brainstorm (deferred judgement)

**What it fixes:** generating three safe options and calling it ideation; judging ideas before they have had a chance to breed; mistaking an interview with the user for a brainstorm.

**When to run:** only on open / creative questions — the user asks for ideas, "头脑风暴", "还有什么可能", or has not fixed the approach. Skip on specific questions with a decided scope.

**Procedure — four hard rules, in this order:**

1. **Defer judgement.** While generating, do not evaluate cost, feasibility, quality, or fit. Even "that is obviously impractical" is a judgement — ban it for this phase. Evaluation happens in Step 4, never here.
2. **Quantity first.** Write down 15–30 ideas (T1 at least 12) before reading any of them critically. Target number, not a handful; the count is written down internally (do not display unless `expand`).
3. **Welcome the wild ones.** Deliberately include bold, odd, and apparently impractical ideas. A safe-only set means the brainstorm did not happen. The wild ones are raw material, not candidates for the final option floor.
4. **Combine and improve.** Before clustering, actively merge two ideas, extend one by another's mechanism, or invert an assumption to spawn new ones. Combination is where the non-obvious directions come from.

**Clustering:** group the raw ideas into 3–5 **fundamentally different** directions — difference in core mechanism, not parameters or naming (the three difference levers in Generative 2 still apply). Present ONE menu: direction name + one-line tradeoff + recommended direction. Ask nothing. The user may answer "你定" / "skip" / "go" to accept the recommendation without further questions.

**Hand-off:** Step 4 starts from the selected (or default) direction. The brainstorm's raw ideas are an artifact for `expand`, not a substitute for the comparison matrix.

**Anti-patterns:**

- Asking the user a series of questions and calling it brainstorming — that is an interview, not divergent generation.
- Presenting 3 "wild" options that are just parameter variants of the safe option.
- Killing an idea during generation with "that won't work" — deferred judgement means exactly that.
- Showing all 30 raw ideas by default — the menu is the delivery; the raw pool belongs in the record.

---

## Generative 1: First principles + MECE decomposition

**What it fixes:** copied convention, reasoning by analogy, missed dimensions.

**Procedure:**

1. List every premise the problem treats as a given. Ask of each: is this a fact, or a convention? How far down can it be decomposed?
2. Reduce to irreducible facts — physical constraints, mathematical relations, observed user behaviour, rules that cannot be broken.
3. Derive upward from those facts, not from "how people usually do it".
4. Split the problem space MECE: at any level, sub-problems must be mutually exclusive (no overlap) and collectively exhaustive (no gaps).
5. Test the split. Take a concrete case and check that it lands in exactly one sub-problem. Landing in several, or in none, means the split is wrong.

**Test:** the splitting dimension should come from the structure of the problem itself — time, actor, process stage, constraint type — not from "the usual handful of aspects".

**Anti-patterns:**

- "An app needs to consider tech, product, and operations" — that is a platitude, not a decomposition.
- Sub-problems that overlap, e.g. "performance" and "user experience" sitting at the same level.
- Stopping at "because that's how the industry does it" — precisely what first principles exist to remove.

---

## Generative 2: Parallel options + scoring matrix

**What it fixes:** submitting the first idea, and the self-deception of "I analysed it and still landed on my first instinct".

**Procedure:**

1. Produce enough candidates before evaluating any of them (counts are in the hard floors in SKILL.md).
2. Force differentiation. A new option must differ from existing ones in **core mechanism**. Only three sources of difference count:
   - change the constraint (what if this limit could be relaxed?)
   - change the objective's weighting (what if a different metric came first?)
   - change the layer (what if it were solved upstream, downstream, or somewhere else entirely?)
3. **Hard-constraint gate.** Any option violating a non-negotiable constraint is eliminated outright — it never enters the matrix. A disqualified option scored 8.7/10 is false precision, not analysis.
4. **Dominance check.** If option A is no worse than B on every dimension that matters and better on at least one, B is dominated — say so and skip the matrix. Weighted scoring exists only for genuine trade-offs.
5. Declare evaluation dimensions and weights **before** scoring. Every weight must be justifiable — who cares about this, and why is it worth that much — **and must name its source**: `user-stated` (the user said it matters), `project requirement` (a constraint in the environment dictates it), or `agent judgment` (you decided). A weight is a value judgment; an unlabelled one lets you pass your own preferences off as the user's. If every weight is `agent judgment`, say so in the delivery.
6. Include **reversibility / switching cost** whenever the decision is costly or slow to undo. Two options with equal expected value are not equal if one can be rolled back in an hour and the other cannot.
7. After scoring, report **robustness, not a binary flip test.** Moving one weight up and down and asking "does it flip?" is easy to satisfy and easy to game. State instead how much variation the winner survives — across plausible weight changes, score uncertainty of about ±1, and a pessimistic scenario — and name the specific condition that does flip it. "A wins across the plausible range; it loses only if reliability is treated as a hard constraint" is a result. "A = 8.7" is a number with no error bar.
8. Record why each eliminated option was eliminated — it may revive during the attack phase. Also record why the status quo was rejected; "we have to do something" is not a reason.

**Test:** if two options differ only in parameters, naming, or implementation detail, they are one option.

**Anti-patterns:**

- Three options that are "do it conservatively / normally / aggressively" — that is interpolation along one axis, not three options.
- The matrix selects exactly what you wanted to recommend from the start, with no explanation.
- Weights written as "25% each" — that means the weights were never considered.

---

## Adversarial 1: Red team / blue team rounds

**What it fixes:** the model starts defending its own first draft, and every subsequent analysis becomes motivated reasoning.

**Procedure:**

1. **Steelman.** Build the option under attack up to its strongest form — supply the preconditions it deserves, grant it its most favourable assumptions, implement it the best way it could be implemented. Attacking a weak version proves nothing.
2. **Red team.** Hunt for defects. Each defect must state: trigger condition, severity, and likelihood — where `unknown` is a legitimate value — plus the evidence basis: observed, sourced, inferred, or speculative. A fabricated "medium" is worse than an honest "unknown". "There may be compatibility risks" is not a defect — it cannot be adjudicated.
3. **Blue team.** For each defect, either give a fix or argue explicitly that it cannot be fixed. Unfixable defects go straight into the risk section of the conclusion. **Patch budget:** a patch that changes the option's core mechanism, adds a major dependency, or moves its cost by an order of magnitude is not a patch — it is a new option and must re-enter comparison as one.
4. Record every belief this round materially moved, with its new status: supported, strengthened, weakened, falsified, or unresolved. **Each update must name the evidence or observation that moved it** — a measurement, a source, a test result, a specific argument — not "the attack provided further support". A status change with no stated cause is an adjective, not an update. Do not manufacture falsifications to satisfy a count — a belief that survived a real attack is recorded as strengthened, and that is a result, not a failure. An update counts as material only if it changed at least one of: feasibility, option ranking, key risk, confidence, the revision condition, or the next action.
5. Repeat for the required number of rounds (see hard floors), each round attacking the previously patched version. **Change lens each round** — technical, economic, operational, user, security, time, incentive. Two rounds from the same lens find the same defects twice and count them as two. This is angle coverage, not independence: the same model attacking itself from six directions still shares one set of blind spots, and nothing here claims otherwise. An attack sequence may stop early — below the round floor — when the winner has survived every applicable angle and no decision-critical belief is unresolved; state the reason in one line.
6. If a round produces no decision-relevant defect and no material belief update, the attack was too weak. Switch angle and redo — do not record it as a pass. A round that finds a real defect whose fix survives is legitimate work even when every core belief ends up strengthened.

**Attack angles available to the red team** (do not use only the first):

- Premise failure: under what conditions does the option's dependency not hold?
- Boundaries and extreme inputs: what happens at 10x, 100x scale?
- Second-order effects: what does success itself set off?
- Implementation failure: what happens when people do not execute as designed?
- Time: does it still hold in six months, in three years?
- Inversion: if you wanted this option to fail, how would you guarantee it?
- Selection: why did the winner win? What hidden assumption in the scoring — a weight, a declared constraint, a feasibility judgment — would hand the win to the runner-up? Attack the ranking, not only the ranked.
- Evidence quality: does the supporting evidence actually support the claim — and do the sources trace back to a single origin? Trace each claim one step further: `claim → source → primary origin`. Four articles citing one press release are one source, not four; two vendors quoting one benchmark are one measurement, not two. Confirmations count as independent only when their sources, methods, or data-generating processes are genuinely separate.
- Base rates: what do historical rates say, and is this case genuinely different or just being treated as special?
- Incentives: does anyone involved benefit from this looking true — vendors, advocates, the model itself?
- Measurement: does the metric being cited actually measure the thing that matters?
- Goodhart: once people know which number is being watched, will they optimise the number instead of the goal?

**Anti-patterns:**

- Attacking the weak draft you wrote yourself (straw man).
- A defect list full of "watch out for X" with no trigger condition.
- The blue team patches every defect at zero cost — real patches always cost something.

---

## Adversarial 2: Falsification + pre-mortem

**What it fixes:** confirmation bias toward supporting evidence, and systematic overconfidence in the probability of success.

**Procedure:**

1. **Actively falsify.** Write down explicitly: "if my conclusion is wrong, what is the most likely reason?" Then go looking for that evidence. When counter-evidence is found, present it as found — never soften it.
2. **Weigh counter-evidence.** Deliberately list evidence for and against, then compare their **quality** — source reliability, sample size, recency — not just their quantity.
3. **Pre-mortem.** Assume you are in the future and the option has failed completely. Work backwards for five minutes to find why. Write 3-5 specific causes of death, each following the chain: cause → observable mechanism → intermediate signal → failure condition → consequence. A chain you cannot attach a signal to is a narrative, not a cause. "Poor execution" is a symptom, not a cause of death.
4. **Falsification / revision condition.** State explicitly: "if signal X appears, this conclusion should be overturned or reopened." For technical conclusions the signal is a fact (`benchmark < X`); for design conclusions it is an observed failure (playtesters cannot parse the wave rhythm); for preference questions it is the preference itself. If you cannot write one, the conclusion is not falsifiable — which means there is no conclusion.
5. **Reference class.** Before stating any probability of success or any "this should take about N", name the base rate for comparable cases and say why this case should deviate from it. "Similar migrations succeed about a third of the time; ours differs because X" is reasoning. "This should be fine" is a mood. The burden is on the claim of exceptionality, and it sits with whoever is claiming it.
6. **Confidence statement.** Attach a confidence level (high / medium / low) and name the main source of uncertainty. `high` is earned only when all four hold: no unresolved decision-critical belief, no unverified conclusion-critical claim, the ranking survives reasonable weight perturbation, and no contradiction remains open. Otherwise it is `medium` or `low` — a confident tone is not a confidence level.

**Test:** an unfalsifiable conclusion is not a strong conclusion, it is an evasion.

**Anti-patterns:**

- "All things considered, option A is better" — with no statement of when A becomes wrong.
- A pre-mortem that lists "poor team communication" — that is a symptom of a cause of death, not the cause.
- Finding counter-evidence and appending "but the overall impact is limited" without support.

---

## Choosing a combination

| Situation | Combination |
|-----------|-------------|
| Brand new / open idea request | Divergent brainstorm → parallel options + MECE split → light attack (1 round) |
| Existing options to compare | Parallel options + scoring matrix → full attack |
| Option already chosen | Steelman → red/blue + falsification → verify |
| Pure ideation with no decision at stake | Divergent brainstorm → cluster → **no matrix, no pre-mortem** — just the menu with a recommendation |
| Debugging — a symptom, no known cause | Competing hypotheses → discriminating observations → cheap tests → elimination. No matrix, no pre-mortem. |
