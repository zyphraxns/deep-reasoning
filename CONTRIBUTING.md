# Contributing

Thanks for considering a contribution. This project is a skill — a set of instructions for an AI agent — so the most valuable contributions are usually to the text, not to the code.

## The most useful kind of report

If you ran the skill and a model interpreted a rule **the wrong way**, that is a bug in the instructions. Please open an issue and include:

1. the rule as written (quote it)
2. what the model did instead
3. what you expected

Ambiguity is the failure mode this project exists to remove. A rule that can be read two ways will be read the wrong way eventually.

## Other welcome contributions

- **Platform adapters.** `adapters/workbuddy/` covers one platform. Adapters for API-level `reasoning_effort` parameters, IDE agents with a thinking-budget toggle, or CLI agents with a reasoning key in their config file are all welcome. See `adapters/workbuddy/README.md` for the shape.
- **Anti-patterns.** If you have seen a model defeat one of the techniques, add it to the anti-pattern list in `references/techniques.md`. Concrete and observed beats hypothetical.
- **Attack angles.** New red-team angles that reliably surface real defects.
- **Translations.** The READMEs are English and Chinese. Additional languages are welcome; keep the language switcher line at the top consistent.

## Guidelines

- **Keep the model's context budget in mind.** `SKILL.md` is loaded whenever the skill triggers. `references/` is loaded on demand. Detailed material belongs in `references/`; `SKILL.md` holds the procedure and the hard rules.
- **Write in imperative form.** "Verify the claim" rather than "you should verify the claim".
- **State rules in a decidable way.** A rule a model cannot check itself against is decoration.
- **Do not add rules that contradict the generate/display separation.** The process must run in full; only the delivery is compressed. Any change that lets compression reach into the thinking stage will be rejected.
- **Keep it honest.** This skill cannot raise a model's compute ceiling, and both READMEs say so. Do not market it as something it is not.

## Pull requests

Small and focused beats large and sweeping. If a change rewrites the structure of `SKILL.md`, open an issue first so we can agree on the direction before you write it.

If you change `SKILL.md`, check whether `references/` still matches it, and vice versa. Details that live in one place and are restated in the other will drift.

## License

By contributing, you agree your contributions are licensed under the [MIT License](LICENSE).
