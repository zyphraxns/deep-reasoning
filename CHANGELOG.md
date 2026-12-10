# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-12-10

First formal release. Bundles the initial skill and every refinement made
between 2026-09-18 and 2026-12-10 — three review-patch rounds, an eval
harness with blind A/B runs, and the brainstorm / next-step additions.

### Added

- **Divergent brainstorm (Step 3)** for open / creative questions: 15–30
  ideas generated internally with judgement deferred, clustered into 3–5
  fundamentally different directions, presented as one skippable menu with
  a recommendation. Steps after it renumbered to 4–7.
- **Actionable next step** as a never-drop delivery category (now five):
  one concrete, decidable action with owner / first checkpoint, not
  "consider X".
- **Eval harness** (`evals/`): task bank, scorecard, and recorded results —
  first pass, blind A/B with sub-agents, follow-up fix verification, and a
  debug-flow / decision-quality run.
- WorkBuddy adapter (`adapters/workbuddy/`): reference implementation of
  the Step 0 reasoning-budget check.

### Changed

- Checklist grew 26 → 30 → 36 items as rules landed; the count is verified
  against the checkboxes in the file.
- Scoring now requires a gate before scoring (hard-constraint violations
  are eliminated, never scored), plus dominance checks and named weight
  provenance (`user-stated` / `project requirement` / `agent judgment`).
- Reversibility and switching cost are scoring dimensions for costly or
  hard-to-undo decisions.
- Belief ledger: every material update records its new status
  (supported / strengthened / weakened / falsified / unresolved), with an
  explicit definition of "material".
- Verification is interleaved (check load-bearing facts as they surface)
  rather than a terminal step; delivery cites artifacts, not conclusions.
- External-verification scope narrowed to claims the conclusion depends on.
- Expanded mode replays only artifacts actually written during the run;
  post-hoc reconstruction is explicitly banned.

### Fixed

- Self-check count corrected (26, not 18) and synced across files.
- External-verification contradiction between skill text and checklist.
- Debug-flow wording, material-update definition, and honest-expanded-mode
  wording from review patches and eval findings.
- Duplicated passages in both READMEs and a dropped "Generative 1" heading
  in `references/techniques.md`.

## [Unreleased]

[1.0.0]: https://github.com/zyphraxns/deep-reasoning/releases/tag/v1.0.0
