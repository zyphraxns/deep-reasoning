# Worked example

A simulated run, to show what the skill actually changes. The question is deliberately mundane — the point is the structure, not the topic.

## Input

```
满油门：我们 12 人的团队要不要把 6 个仓库合成一个 monorepo？
```

## What the skill forces internally

Because the question is open, a real divergent brainstorm runs first: 21 ideas generated internally with judgement deferred (including "delete half the repos", "vendor the CI", "ban cross-repo edits", "hire a coordinator", "do nothing"). They are clustered into 5 directions and ONE menu is shown with a recommendation (direction C); the user may reply "你定" to accept. No questions asked. The 21 raw ideas stay in the internal record (available via `expand`).

Six options, three attack rounds, three material belief updates, independently confirmed facts. The user never sees most of it.

The six options, and why they count as six rather than one idea wearing five hats:

| Option | Core mechanism |
|--------|----------------|
| A. Full monorepo | Change the topology — all 6 repos into one |
| B. Partial consolidation | Change the topology, but only for the 3 tightly coupled repos |
| C. Polyrepo + shared CI and versioned internal packages | Keep topology, add coordination machinery |
| D. Monorepo for source, independent deploy pipelines | Hybrid — topology changes, release boundaries do not |
| E. Fix the actual bottleneck with a build system (Nx / Bazel / Pants) | Reject the premise: topology may not be the root cause |
| F. Change nothing — keep six repos and the current workflow | Status quo: price the possibility that the coordination pain is tolerable |

E exists because first-principles decomposition asked whether repo layout was a cause at all. Without that option, every other candidate would have been a variant of "merge or don't merge".

F is in the table because an option set of "merge / partly merge / reorganise" quietly assumes that something must be done. It was eliminated by the gate rather than outscored: the user stated that cross-repo changes are already blocking work, so "tolerate it" violates a stated constraint. Had the pain been merely annoying, F would have won on cost and reversibility.

## Compressed delivery (default output)

```
前提：你问的是仓库拓扑，但你描述的痛点（跨仓库改动要开 6 个 PR）来自共享 CI 缺失，
而非目录分离本身。

## 结论
**推荐**：先做 C（polyrepo + 共享 CI + 内部包版本化），暂不动仓库拓扑

**为什么是这个**：
1. 实测共享代码只占 4.2%，且集中在 2 个包 —— 合仓能消除的重复远小于预期，
   而迁移成本是即时的
2. 过去 12 个月内部包版本冲突只发生 3 次 —— 支撑「合仓才能治版本地狱」的证据不成立
3. C 可逆，A 不可逆：C 做完若仍不够，再走 B 的迁移路径，代价是叠加的而非重复的

**最大风险**：共享 CI 落地后主干构建时长上升 —— 触发条件：单次 CI 超过 15 分钟时，
团队会开始绕过流水线本地合并，回到原点

**可执行下一步**：本周内跑一个 30 分钟的共享 CI 原型（只接 2 个仓库），周五用构建时长和合并冲突率两个数字决定是否推广到全部 6 个仓库。

**置信度**：中高，不确定性主要来自 4.2% 这个占比只统计了源码行数，
未包含接口耦合与发布节奏耦合

**推翻条件**：若实测共享代码占比 > 15%，或跨仓库改动频率 > 每周 5 次，
则应直接走 B 而非 C

**已核查**：跑了仓库间依赖统计（共享代码 4.2%）、查了近 12 个月的包版本冲突记录
（3 次）、确认了各方案的部署复杂度差异

[过程行——仅当上方有可查验的产物时打印，否则省略]
*过程：6 方案 · 3 轮对抗 · 独立确认 3 处 · 信念更新 3 条。*
```

## What the three material belief updates were

The compressed output shows only one of them. Internally all three were recorded with their status — in this run all three landed as **falsified**, because each was settled by measurement rather than argument. In a live run, expect a mix: strengthened and weakened entries are the normal case, and a ledger that is all one status deserves suspicion.

| Assumption | Status | Why | Impact |
|------------|--------|-----|--------|
| "Merging repos reduces cross-repo coordination" | falsified | Most of that benefit comes from shared CI, which is achievable without merging | Removes the main argument for A |
| "The 6 repos share a lot of code" | falsified | Measured: 4.2%, concentrated in 2 packages | Reframes the problem as a 2-package problem |
| "Team growth makes polyrepo version conflicts inevitable" | falsified | 3 conflicts in 12 months; growth is gradual, not a cliff | Removes the urgency argument |

An empty table here means the attack phase did not happen. A table where every row is the same status is nearly as suspicious — real attacks move beliefs in both directions.

## Pre-mortem (leading cause of death)

> The team ships shared CI in month one. Main-branch build time grows from 6 to 18 minutes as more packages join the pipeline. Developers start merging locally to skip it. Within a quarter the pipeline is advisory, the original coordination pain is unchanged, and two weeks of CI work are sunk.

Note that "poor execution" would have been rejected. A cause of death needs a causal chain.

## What "expand" adds

The full record: the problem definition, the six-option table with preconditions and failure modes, the scoring matrix with declared weights and the source of each weight, the robustness statement showing what variation the winner survives and what flips it, all three attack rounds with red-team defects and blue-team patches, and the verification log.

## What the skill did not do

It did not raise the compute ceiling. It did not make the analysis correct — it made it *checkable*. The 4.2% figure was measured, not recalled; the falsification condition is stated, so the conclusion can be overturned by evidence rather than by argument.
