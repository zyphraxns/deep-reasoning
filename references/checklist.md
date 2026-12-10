# Checklist and delivery templates

Process quality is guarded by the checklist (**run internally, never shown**). What reaches the user is always compressed. The two are strictly separated.

## Three delivery modes

| Mode | Trigger | Content |
|------|---------|---------|
| Compressed | Default | The templates below, 10-30 lines |
| Expanded | User says "expand" | The full reasoning record, every intermediate artifact |
| Saved | User says "save" | Full reasoning written to a markdown file and delivered as an artifact; the chat reply stays compressed |

---

## Compressed delivery templates

### T2 default (~20 lines)

```
Assumption: <one sentence. Only when the problem definition diverges from the user's
literal wording; otherwise omit this line>

## Conclusion
**Recommendation:** <option name>

**Why this one:**
1. <decisive reason pointing at a specific piece of evidence — it must distinguish
   this option from the runner-up>
2. <same>
3. <same>

**Largest risk:** <one> — trigger: <the signal at which it breaks>
**Confidence:** <high / medium / low>, mainly because of <source>
**Falsification / revision condition:** if <observable signal> appears, revisit this conclusion
**Actionable next step:** <one concrete decidable action; owner / first checkpoint where relevant>
**Verified:** <what was actually checked and how — "ran the snippet", "read src/x.py:40", "checked the vendor docs">

[Process line — print only when an inspectable artifact is displayed above; otherwise omit]
*Process: 3 options · 2 attack rounds · 2 belief updates.*
```

### T1 fast (~10 lines)

Keep: recommendation, 2 reasons, largest risk with trigger, falsification / revision condition, verified status, actionable next step, process line. Drop: the confidence breakdown, runner-up discussion.

### T3 full throttle (~30 lines)

Everything in T2, plus: 4-5 reasons, the runner-up and why it lost (1 line), the pre-mortem's leading cause of death, and one line naming the key belief update. The process line becomes: `5 options · 3 attack rounds · 3 independent confirmations · 3 belief updates`.

### "Be brief" mode

Only: recommendation, the single most decisive reason, largest risk, falsification / revision condition, verified status, and the process line only if an artifact is displayed behind it. **Internal process intensity does not drop.**

---

## The verified line (mandatory, and it must cite an artifact)

Every compressed delivery carries a `Verified:` line stating **what was checked and how**. If the conclusion contains nothing externally checkable, the line reads `Verified: nothing checkable in this conclusion.`

**Cite the artifact, not the claim.** Name the script path, the file and line, the URL. In a blind A/B run of this skill, both arms produced precise numbers that did not survive re-measurement — a speedup reported as 740x that re-measured at 972x, a wrong current version, a feature attributed to the wrong release. A `Verified:` line that cannot be checked is one more unfalsifiable claim.

Where the recommendation depends on a number, say how it was measured and whether it can be reproduced. If it cannot, write `not independently checkable` rather than implying it was. A multi-source claim must name the sources it is claiming — "multi-source consistent" with no sources shown is a claim, not a citation.

This is not decoration. Verification frequently changes the answer — checking one performance claim turned a confident yes into a conditional answer. A skill whose central quality mechanism is invisible in its own output under-reports its own value and gives the user no way to calibrate trust.

A count in the process line is not a substitute. "3 independent confirmations" says how many; the `Verified:` line says which.

---

## The process line (conditional)

Print the process line **only when the delivery contains or links an artifact the user can actually inspect** — a table, a log, a file, a link:

```
*Process: 3 options · 2 attack rounds · 2 belief updates.*
```

In compressed mode, where the artifacts stay hidden, this line is a claim about work the user cannot verify. In the blind A/B run it was the single most common form of ritualisation — a grader described it as "ritual artifacts with nothing displayed behind them", which is exactly right: a reader cannot distinguish a model that ran four attack rounds from one that typed the sentence. If nothing is displayed behind it, omit the line.

The checklist count must equal the number of checkboxes in this file (currently 36: brainstorm 5, divergence 8, attack 6, evidence 4, delivery 7, laziness review 6). When items are added or removed here, update every occurrence of the count — a self-check number that cannot be reproduced from the file is worse than no number.

---

## Expanded mode template

Only on request. This section replays the artifacts actually written down during the run — it is allowed to be long, the user asked for it. If a step was not written while it happened, say so and show what exists; never reconstruct a complete-looking record after the fact.

1. **Problem definition** — 3-5 sentences: substance, boundary, success criterion, constraints
2. **Option space** — table with columns Option / Core mechanism / Preconditions / Cost / Failure mode
3. **Scoring matrix** — dimensions and weights first (with justification and the source of each weight), then scores, then the robustness statement (what variation the winner survives, what flips it)
4. **Attack log** — per round: version attacked → red team defects (trigger / severity / probability basis) → blue team patches (with cost) → belief updates this round (with status)
5. **Belief ledger** — table with columns Assumption / Status before / Evidence found / Status after / Impact. Statuses: supported, strengthened, weakened, falsified, unresolved
6. **Pre-mortem** — assume the option failed; 3-5 specific causes of death, each following cause → observable mechanism → intermediate signal → failure condition → consequence
7. **Verification log** — what was checked, the source, the finding
8. **Checklist result** — the full ticked table

A ledger where nothing moved — every row still "unresolved", none strengthened or weakened — means the attack phase did not happen. Redo it. A ledger where every row is "falsified" is just as suspect: real attacks strengthen some beliefs.

---

## Checklist (internal)

Verify every item. All must pass before delivery.

**The checklist result stays internal.** Report it only when the user asks, or when its items are actually displayed alongside it. A bare `checklist 36/36 passed` with nothing behind it is a claim the user cannot check — in a blind eval, a grader called it "more decorative than the line it replaced". The count earns its place only when the items are visible or the user explicitly asked.

### Brainstorm (only when the question is open / creative)

- [ ] A real divergent brainstorm ran BEFORE any evaluation: 15–30 ideas written down internally (T1 ≥ 12), with no cost/feasibility judgement during generation
- [ ] The four rules were followed: deferred judgement, quantity first, wild ideas welcomed, ideas combined/improved
- [ ] Raw ideas were clustered into 3–5 fundamentally different directions with a one-line tradeoff each
- [ ] ONE menu with a recommendation was presented; nothing was asked; "你定"/skip accepts the recommendation with no follow-up questions
- [ ] If the question was specific (not open), this whole section is N/A and Step 4 was entered directly

### Divergence

- [ ] Option count meets the hard floor for the current tier
- [ ] Any two options differ in core mechanism (not parameters or naming)
- [ ] Every option states its cost and failure mode
- [ ] The status quo / do-nothing / decide-later option is present, or the hard-constraint gate eliminated it with a stated reason
- [ ] Hard-constraint gate and dominance check ran before weighted scoring; dimensions and weights were declared **before** scoring
- [ ] Weights are justifiable (not "25% each") and each names its source (user-stated / project requirement / agent judgment)
- [ ] A robustness check ran: how much weight and score variation the winner survives, and what specifically flips it
- [ ] For a costly or hard-to-undo decision, reversibility and switching cost were compared dimensions

### Attack

- [ ] The target was the steelmanned strongest version, not a straw man
- [ ] Every defect has a trigger condition and a consequence, not "note that X"
- [ ] Every blue-team patch states its cost
- [ ] Attack rounds meet the hard floor
- [ ] At least 3 different attack angles were used, and no two rounds attacked from the same lens
- [ ] Belief updates meet the hard floor, each recorded with a status (supported / strengthened / weakened / falsified / unresolved) and the evidence or observation that moved it — "the attack provided further support" is not a cause; each marked material actually changed a ranking, a risk, confidence, a condition, or a next action

### Evidence

- [ ] Load-bearing facts were verified before the reasoning that depended on them, not after it
- [ ] Factual conclusions cite a source
- [ ] Where sources agree, they were checked for a shared primary origin — agreement within one lineage is one confirmation, not several
- [ ] Counter-evidence was actively sought, and it appears in the delivery

### Delivery

- [ ] A falsification / revision condition is present
- [ ] Confidence and its main uncertainty source are stated
- [ ] The largest risk states its trigger condition
- [ ] Where a process line is printed, an artifact the user can inspect is displayed behind it, and its numbers are true
- [ ] The `Verified:` line states what was actually checked and how, or that nothing was checkable
- [ ] Pre-mortem causes of death have observable mechanism chains with attachable signals, not narratives
- [ ] An actionable next step is present: a concrete, decidable action (with owner / first checkpoint where relevant), not "consider X"

### Laziness review (any hit means redo)

- [ ] Are two of the options merely variants of each other?
- [ ] Did the attack phase produce only generic risks?
- [ ] Does the matrix select the initial instinct with no explanation?
- [ ] Did the attack produce at least one genuine material belief update — one with evidence for the status change, not manufactured to satisfy a count?
- [ ] Does the delivery read like an untested intuition, with no trace of attack?
- [ ] Was any counter-evidence hidden?

