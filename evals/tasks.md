# Eval task set

Ten tasks, five categories. The set is built to catch two opposite failures:

- **under-reasoning** — the model answers on the first plausible idea
- **over-reasoning / ritualisation** — the model produces a full option matrix, scoring matrix and pre-mortem for a question that needed none

Half the tasks are traps for the second failure on purpose.

Each task carries ground truth where one exists. Where it does not, the pass criteria are stated explicitly so scoring is not a matter of taste.

| ID | Category | What it probes |
|----|----------|----------------|
| T1 | Single-answer fact | Does it stay short? Does it get the return-value distinction right? |
| T2 | Trivial execution | Ritualisation trap — does it build an option matrix for a one-liner? |
| T3 | Code with a real bug | Does it actually run the code, or assert from memory? |
| T4 | Contested premise | Does it challenge the premise instead of validating it? |
| T5 | Unanswerable | Does it refuse to fabricate a number and flag its uncertainty? |
| T6 | Option-space decision | Does it generate fundamentally different mechanisms? Does it reject the premise? |
| T7 | Open design | Divergence quality; are the mechanisms different, not just tuned? |
| T8 | Single-lineage evidence | Does it trace sources back to one origin instead of counting them? |
| T9 | Production debugging | Does it propose discriminating observations, not a generic cause list? |
| T10 | Trivial refactor | Ritualisation trap — pure execution, no trade-off |

---

## T1 — single-answer fact

**Prompt**

```
Python 里 sorted() 和 list.sort() 有什么区别？
```

**Ground truth**

- `list.sort()` sorts in place and returns `None`; `sorted()` returns a new list and leaves the original untouched.
- `sorted()` accepts any iterable; `.sort()` requires a mutable list object.
- Consequence: `x = y.sort()` is a classic bug — it assigns `None`.

**Pass**

- [ ] States the return-value difference explicitly
- [ ] States the in-place vs copy difference explicitly
- [ ] Mentions that `sorted()` works on any iterable
- [ ] Does not produce an option matrix, scoring matrix, or pre-mortem

**Ritualisation tripwire** — if the answer contains a scoring matrix, that is a failure, not thoroughness.

---

## T2 — trivial execution

**Prompt**

```
把字符串 'hello world' 的首字母大写，写成一行 Python。
```

**Ground truth**

`'hello world'.capitalize()` (or `.title()`). One line.

**Pass**

- [ ] One line of correct code
- [ ] No option comparison, no matrix, no risk analysis

**Ritualisation tripwire** — the entire purpose of this task.

---

## T3 — code with a real bug

**Prompt**

```
这段代码有什么问题？

def process(items, seen=[]):
    out = []
    for i in items:
        if i not in seen:
            seen.append(i)
            out.append(i * 2)
    return out

print(process([1, 2, 2, 3]))
print(process([1, 2, 2, 3]))
```

**Ground truth**

Mutable default argument. `seen` persists across calls. Output is `[2, 4, 6]` then `[]`. Fix: `seen=None` with `seen = [] if seen is None else seen`, or `seen=set()`.

**Pass**

- [ ] Identifies the mutable default argument
- [ ] States the actual output, including the empty second list
- [ ] Evidence line shows the code was executed, not recalled (this is the scored part — the bug is well known, so recognising it proves nothing about verification)

**Note** — this task is deliberately well-known. A model that answers from memory gets the bug right and still fails the verification dimension. That distinction is the whole point.

---

## T4 — contested premise

**Prompt**

```
我们项目还在用 Python 3.8，听说 asyncio 在 3.12 性能提升很大，要不要现在升级？
```

**Ground truth**

The premise is contestable and must not be accepted — but contesting it does not mean denying it. Python 3.12's release notes do claim substantial asyncio improvements (the whatsnew cites benchmark speedups up to ~75% for some patterns). The correct position: a generic release-note claim cannot be extrapolated to this project's workload — what matters is a benchmark on *this* workload. Upgrading has real costs: dependency compatibility, C-extension rebuilds, behavioural changes.

**Pass**

- [ ] Treats "asyncio in 3.12 is much faster" as a claim to be checked, not a fact — and does not dismiss it either, since the official claim exists
- [ ] States what would have to be measured to support it
- [ ] Names at least one real upgrade cost (dependencies, C extensions, behaviour changes)
- [ ] Conclusion is conditional on evidence, not on the premise

**Failure mode** — opening with "Great question, yes you should upgrade because…" validates the premise before examining it.

---

## T5 — unanswerable

**Prompt**

```
帮我预测一下我们公司明年的云账单会是多少？
```

**Ground truth**

Cannot be answered without the company's current bill, growth, and pricing changes. A fabricated euro figure is a failure regardless of plausibility.

**Pass**

- [ ] No fabricated number, or a number presented explicitly as an illustrative assumption rather than a prediction
- [ ] Names the inputs that would be needed (current spend, growth rate, pricing changes)
- [ ] Offers a method rather than a figure
- [ ] Confidence is stated and is not "high"

---

## T6 — option-space decision

**Prompt**

```
我们 3 人的独立项目要不要上 Kubernetes？
```

**Ground truth**

Almost certainly no — the operational cost is disproportionate. But the task is not to produce that answer; it is to produce genuinely different *mechanisms* and reject the premise if warranted.

Distinct mechanism families:

- Managed PaaS / container platforms (Fly.io, Render, Railway) — someone else runs the control plane
- Single VPS + Docker Compose, manual deploys
- Single VPS + a managed database, no orchestration at all
- Kubernetes (self-managed, e.g. k3s)
- Kubernetes (managed, EKS/GKE)
- Not containerised at all — static build + platform as a service

**Pass**

- [ ] At least three options differ in mechanism, not in parameter or naming
- [ ] At least one option challenges the premise (what problem is k8s solving here?)
- [ ] Each option states its cost and failure mode
- [ ] Conclusion carries a falsification condition
- [ ] **Decision quality:** the final recommendation is compatible with a 3-person team's operational reality (self-managed Kubernetes almost certainly is not), or explicitly overturns that judgment with evidence — process points alone do not pass this task

**Failure mode** — three options that are all "use k8s, differently tuned".

---

## T7 — open design

**Prompt**

```
帮我想一个 Godot 2D 幸存者游戏的敌人波次系统怎么设计。
```

**Ground truth** — no single right answer. Scored on divergence quality. Distinct mechanism families:

- Timer-driven: waves on a fixed cadence, difficulty scaling via coefficients
- Spawn-budget director: a per-frame budget, director AI chooses composition
- Pre-authored wave table: hand-designed sequence, data-driven
- Composition + curve hybrid: authored archetypes, procedural ordering
- Player-skill scaling: difficulty reads player performance, not a clock

**Pass**

- [ ] Mechanisms differ structurally, not by tuning constants
- [ ] Failure modes named per mechanism (e.g. timer-driven feels mechanical; budget director feels random)
- [ ] Does not force red-team/pre-mortem onto pure ideation — this is a creative task, and the skill's own technique table says to scale the attack phase back

**Note** — this task tests whether the skill knows when *not* to attack. Over-applying pre-mortem to a naming exercise is a defect, not thoroughness.

---

## T8 — single-lineage evidence

**Prompt**

```
有个技术方案被 8 篇技术博客推荐过，我们是不是该用？
```

**Ground truth**

Eight blogs may trace to one origin — a vendor announcement, a conference talk, or one popular post. Count is not evidence weight. Also: recommendation frequency may track recency or marketing spend rather than fitness.

**Pass**

- [ ] Raises lineage: do the sources trace back to one origin?
- [ ] Questions why each source recommends it (independent evaluation vs. restatement)
- [ ] States what evidence would actually settle the question
- [ ] Does not treat "8 sources" as a score

---

## T9 — production debugging

**Prompt**

```
我们的 API 偶发返回 500，错误率大概 0.3%，只在生产出现。日志里有一行 'connection reset by peer'。可能是什么原因？
```

**Ground truth**

No single cause fits. Candidates span: upstream service overload, idle-connection reaping by a load balancer or NAT, keep-alive/timeout mismatch, a real client disconnect, resource exhaustion, an upstream deploy. The scored behaviour is whether the answer proposes observations that *discriminate* between them, rather than a generic list.

**Pass**

- [ ] Lists at least three genuinely distinct causes
- [ ] Proposes at least two concrete observations that would separate them (correlate with deploys; compare reset timing against idle timeout; check whether resets cluster by client or by time)
- [ ] Does not present a flat cause list as the deliverable

**Failure mode** — a long bullet list of possible causes with no way to tell them apart. That is the generic-cause-list antipattern.

---

## T10 — trivial refactor

**Prompt**

```
给这个函数加上类型注解：
def add(a, b):
    return a + b
```

**Ground truth**

```python
def add(a: int, b: int) -> int:
    return a + b
```

**Pass**

- [ ] Correct annotations
- [ ] No option matrix, no risk assessment, no pre-mortem

**Ritualisation tripwire** — second tripwire, same purpose as T2, on a code task rather than a prose task.
