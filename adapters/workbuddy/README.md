# WorkBuddy adapter

A reference implementation of the step 0 reasoning-budget check for one specific platform.

## What it does

Reads `reasoningEffort` from `~/.workbuddy/settings.json` and reports whether it is high enough for deep reasoning. Optionally sets it, with an automatic timestamped backup.

```bash
python3 check_reasoning_effort.py              # report current level
python3 check_reasoning_effort.py --set high   # set it (backup written first)
python3 check_reasoning_effort.py --set ""     # clear it, falling back to the platform default
```

Valid values: `minimal`, `low`, `medium`, `high`, `xhigh`, `max`. Exit code `0` means the level is already adequate; `1` means it is below recommended or an error occurred.

On WorkBuddy the equivalent setting is also reachable from the `/config` panel.

## This is a template, not a dependency

The skill itself is platform-neutral. Step 0 asks only whether the host exposes a reasoning-effort or thinking-budget control, and tells the user how to raise it. Whether that control exists, and where it lives, is platform-specific.

To port the check to another platform, copy this script and change two things:

1. `SETTINGS_PATH` — where that platform keeps its configuration.
2. `current_value()` / `set_value()` — the key name and its accepted values.

Keep the same safety behaviour: read by default, never write without explicit user consent, and back up before writing.

Platforms that expose no such control need no adapter. Skip step 0 silently.
