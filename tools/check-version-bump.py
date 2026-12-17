#!/usr/bin/env python3
"""Fail a pull request that changes a plugin without bumping its version.

    python3 tools/check-version-bump.py <base-ref>      # e.g. origin/main

Claude Code only offers an update when a plugin's version changes, so a merged
edit that keeps the old version never reaches anyone who already installed it.
For every plugin with a local source in .claude-plugin/marketplace.json, any
change under its directory requires plugin.json's version to be higher than on
<base-ref>. A plugin that is new on this branch passes.

Needs git and nothing else. Exit code 0 = fine, 1 = a bump is missing.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True)


def parse(version: str) -> tuple[int, ...]:
    return tuple(int(part) for part in version.split("."))


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__.strip().splitlines()[2].strip(), file=sys.stderr)
        return 2
    base = sys.argv[1]
    if git("rev-parse", "--verify", "--quiet", base).returncode != 0:
        print(f"base ref {base!r} not found — fetch it first (actions/checkout needs fetch-depth: 0)", file=sys.stderr)
        return 2

    marketplace = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text())
    failures = 0
    for entry in marketplace.get("plugins", []):
        source = entry.get("source")
        if not isinstance(source, str):
            continue  # linked from another repo; versioned there
        plugin_dir = source.removeprefix("./")
        manifest = f"{plugin_dir}/.claude-plugin/plugin.json"

        changed = git("diff", "--name-only", f"{base}...HEAD", "--", plugin_dir).stdout.split()
        if not changed:
            continue

        head_version = json.loads((ROOT / manifest).read_text())["version"]
        old = git("show", f"{base}:{manifest}")
        if old.returncode != 0:
            print(f"ok    {entry['name']}: new plugin at {head_version}")
            continue
        base_version = json.loads(old.stdout)["version"]

        if parse(head_version) > parse(base_version):
            print(f"ok    {entry['name']}: {base_version} -> {head_version} ({len(changed)} file(s) changed)")
        else:
            failures += 1
            print(
                f"FAIL  {entry['name']}: {len(changed)} file(s) changed but the version is still "
                f"{head_version} (base {base_version}). Bump it in {manifest} and in the matching "
                f"plugins[] entry of .claude-plugin/marketplace.json, and add a CHANGELOG.md entry.",
                file=sys.stderr,
            )
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
