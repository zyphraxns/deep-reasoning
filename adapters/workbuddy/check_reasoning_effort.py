#!/usr/bin/env python3
"""Check (and optionally set) the WorkBuddy reasoningEffort setting.

Reference adapter for the WorkBuddy platform. The skill itself is
platform-neutral; this script is a template for implementing the step 0
budget check elsewhere. See README.md in this directory.

reasoningEffort controls the depth of model reasoning. Valid values:
minimal, low, medium, high, xhigh, max. Empty means "use product default".

Exit codes:
    0 - already at high / xhigh / max, or a --set succeeded
    1 - below the recommended level, unset, invalid input, or an error occurred
"""

import argparse
import json
import shutil
import sys
from datetime import datetime
from pathlib import Path

SETTINGS_PATH = Path.home() / ".workbuddy" / "settings.json"
VALID = ["minimal", "low", "medium", "high", "xhigh", "max"]
RECOMMENDED = ["high", "xhigh", "max"]
RANKS = {name: i for i, name in enumerate(VALID)}


def load_settings():
    if not SETTINGS_PATH.exists():
        raise SystemExit(f"ERROR: settings file not found: {SETTINGS_PATH}")
    try:
        return json.loads(SETTINGS_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise SystemExit(f"ERROR: cannot parse {SETTINGS_PATH}: {exc}")


def current_value(settings):
    value = settings.get("reasoningEffort")
    if isinstance(value, str):
        value = value.strip()
    return value or None


def report(value):
    if value is None:
        print("reasoningEffort: (unset) -> using product default")
        print("STATUS: below recommended")
        print("ADVICE: set to 'high' for deep reasoning, or 'max' for full throttle.")
        return 1
    if value not in VALID:
        print(f"reasoningEffort: {value!r} -> WARNING: not a recognized value {VALID}")
        return 1
    print(f"reasoningEffort: {value}")
    if value in RECOMMENDED:
        print("STATUS: ok")
        return 0
    better = [v for v in VALID if RANKS[v] > RANKS[value]]
    print(f"STATUS: below recommended. Higher options: {', '.join(better)}")
    print("ADVICE: set to 'high' for deep reasoning, or 'max' for full throttle.")
    return 1


def set_value(value):
    if value not in VALID and value != "":
        raise SystemExit(f"ERROR: invalid value {value!r}. Valid options: {VALID} or '' to clear.")
    settings = load_settings()
    previous = current_value(settings)
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    backup = SETTINGS_PATH.with_suffix(f".json.bak-{timestamp}")
    shutil.copy2(SETTINGS_PATH, backup)
    if value == "":
        settings.pop("reasoningEffort", None)
    else:
        settings["reasoningEffort"] = value
    SETTINGS_PATH.write_text(
        json.dumps(settings, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(f"reasoningEffort: {previous or '(unset)'} -> {value or '(unset, product default)'}")
    print(f"Backup written to: {backup}")
    print("NOTE: a running session may need /config or a restart to pick up the change.")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--set", metavar="LEVEL", help=f"set reasoningEffort ({', '.join(VALID)}, or '' to clear)")
    parser.add_argument("--show-path", action="store_true", help="print the settings file path and exit")
    args = parser.parse_args()

    if args.show_path:
        print(SETTINGS_PATH)
        return 0
    if args.set is not None:
        return set_value(args.set)
    return report(current_value(load_settings()))


if __name__ == "__main__":
    sys.exit(main())
