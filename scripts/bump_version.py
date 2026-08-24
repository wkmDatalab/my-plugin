#!/usr/bin/env python3
"""
Pre-commit hook: auto-bumps the patch version in .claude-plugin/plugin.json
whenever a skill file (skills/**/*.md) is staged.
"""

import json
import subprocess
import sys
from pathlib import Path

PLUGIN_JSON = Path(__file__).parent.parent / ".claude-plugin" / "plugin.json"


def get_staged_files():
    result = subprocess.run(
        ["git", "diff", "--cached", "--name-only"],
        capture_output=True, text=True
    )
    return result.stdout.splitlines()


def bump_patch(version: str) -> str:
    parts = version.split(".")
    parts[-1] = str(int(parts[-1]) + 1)
    return ".".join(parts)


def main():
    staged = get_staged_files()
    skill_changed = any(f.startswith("skills/") and f.endswith(".md") for f in staged)

    if not skill_changed:
        sys.exit(0)

    data = json.loads(PLUGIN_JSON.read_text())
    old = data["version"]
    data["version"] = bump_patch(old)

    PLUGIN_JSON.write_text(json.dumps(data, indent=2) + "\n")
    subprocess.run(["git", "add", str(PLUGIN_JSON)], check=True)

    print(f"[hook] plugin version bumped: {old} -> {data['version']}")
    sys.exit(0)


if __name__ == "__main__":
    main()
