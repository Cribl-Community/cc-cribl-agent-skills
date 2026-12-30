#!/usr/bin/env python3
"""Monthly health check: is the latest release sound, and are the skills current?

    python3 tools/monthly-check.py                    # print the report
    python3 tools/monthly-check.py --report out.md    # also write it as Markdown
    python3 tools/monthly-check.py --no-network       # release checks only

Checks, per plugin with a local source in .claude-plugin/marketplace.json:

  release   plugin.json and marketplace.json agree; CHANGELOG.md has an entry for
            that version; the newest tag matches it and sits on main; no
            release/* branch is left over after its merge.
  docs      the Cribl version the docs site serves (its current-version meta tag)
            is not newer than the newest "Cribl X.Y" the skills are written against.
  links     every docs.cribl.io URL in the skills still resolves.

Needs git and the Python standard library, nothing else. Exit code 0 = clean,
1 = at least one finding, 2 = the check itself could not run.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS_HOME = "https://docs.cribl.io/"
USER_AGENT = "cc-cribl-agent-skills-monthly-check/1.0"
TIMEOUT = 20

URL_RE = re.compile(r"https://docs\.cribl\.io[^\s)\"'<>`\]]*")
STAMP_RE = re.compile(r"\bCribl(?: Stream| Edge| Search| Lake)? (\d+)\.(\d+)\b")
DOCS_VERSION_RE = re.compile(r"<meta name=\"?current-version\"? content=\"?(\d+)\.(\d+)")
SOFT_404_RE = re.compile(r"<title>404 Page not found|og:url\" content=\"https://docs\.cribl\.io/404\.html|og:url content=\"https://docs\.cribl\.io/404\.html")
TEXT_SUFFIXES = {".md", ".txt", ".py", ".sh", ".json", ".yml", ".yaml"}


class Report:
    def __init__(self) -> None:
        self.sections: list[tuple[str, list[str], list[str]]] = []

    def add(self, title: str, findings: list[str], notes: list[str]) -> None:
        self.sections.append((title, findings, notes))

    @property
    def findings(self) -> int:
        return sum(len(f) for _, f, _ in self.sections)

    def markdown(self) -> str:
        lines = ["## Monthly check", ""]
        lines.append(f"**{self.findings} finding(s).**" if self.findings else "**All checks passed.**")
        for title, findings, notes in self.sections:
            lines += ["", f"### {title}", ""]
            lines += [f"- [ ] {f}" for f in findings]
            lines += [f"- {n}" for n in notes]
            if not findings and not notes:
                lines.append("- ok")
        return "\n".join(lines) + "\n"


def git(*args: str) -> str:
    result = subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True)
    return result.stdout.strip() if result.returncode == 0 else ""


def parse(version: str) -> tuple[int, ...]:
    return tuple(int(p) for p in version.split("."))


def local_plugins() -> list[dict]:
    marketplace = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text())
    return [p for p in marketplace.get("plugins", []) if isinstance(p.get("source"), str)]


def text_files(directory: Path):
    for path in sorted(directory.rglob("*")):
        if path.is_file() and path.suffix in TEXT_SUFFIXES and "__pycache__" not in path.parts:
            yield path


def check_release(entry: dict) -> tuple[list[str], list[str]]:
    name = entry["name"]
    plugin_dir = ROOT / entry["source"].removeprefix("./")
    findings: list[str] = []
    notes: list[str] = []

    version = json.loads((plugin_dir / ".claude-plugin" / "plugin.json").read_text())["version"]
    if entry.get("version") != version:
        findings.append(f"`{name}`: plugin.json is {version}, marketplace.json says {entry.get('version')}")

    changelog = (ROOT / "CHANGELOG.md").read_text()
    if not re.search(rf"^## \[{re.escape(version)}\]", changelog, re.M):
        findings.append(f"`{name}`: CHANGELOG.md has no `## [{version}]` entry")

    main = "origin/main" if git("rev-parse", "--verify", "--quiet", "origin/main") else "main"
    tags = [t for t in git("tag", "--list", f"{name}--v*").split() if t]
    if not tags:
        findings.append(f"`{name}`: no `{name}--v*` tag exists")
        return findings, notes
    latest = max(tags, key=lambda t: parse(t.split("--v", 1)[1]))
    tagged = latest.split("--v", 1)[1]
    notes.append(f"`{name}` {version}, latest tag `{latest}`")

    if parse(tagged) < parse(version):
        findings.append(f"`{name}` {version} is on main but untagged — the release was merged without `--finish`")
    elif parse(tagged) > parse(version):
        findings.append(f"`{name}`: tag `{latest}` is ahead of plugin.json {version}")
    if subprocess.run(["git", "-C", str(ROOT), "merge-base", "--is-ancestor", latest, main]).returncode != 0:
        findings.append(f"`{latest}` does not point at a commit on `{main}`")

    for branch in git("branch", "-r", "--list", f"origin/release/{name}-v*").split():
        branch_version = branch.rsplit("-v", 1)[1]
        if parse(branch_version) <= parse(tagged):
            findings.append(f"`{branch}` is left over — {branch_version} is already tagged; delete it")
        else:
            notes.append(f"`{branch}` is in flight (not yet tagged) — merge its PR, then run `--finish`")
    return findings, notes


def fetch(url: str) -> tuple[int, str, str]:
    """Return (status, final_url, body_prefix). status 0 = network error."""
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
            return response.status, response.geturl(), response.read(65536).decode("utf-8", "replace")
    except urllib.error.HTTPError as err:
        return err.code, url, err.read(65536).decode("utf-8", "replace")
    except (urllib.error.URLError, TimeoutError, OSError) as err:
        return 0, url, str(err)


def check_docs_version(skill_dirs: list[Path]) -> tuple[list[str], list[str]]:
    stamps: dict[tuple[int, int], set[str]] = {}
    for directory in skill_dirs:
        for path in text_files(directory):
            for major, minor in STAMP_RE.findall(path.read_text(errors="replace")):
                stamps.setdefault((int(major), int(minor)), set()).add(str(path.relative_to(ROOT)))
    if not stamps:
        return [], ["no `Cribl X.Y` version stamp found in the skills — nothing to compare"]
    written_for = max(stamps)

    status, _, body = fetch(DOCS_HOME)
    match = DOCS_VERSION_RE.search(body) if status == 200 else None
    if not match:
        return [f"could not read the current Cribl version from {DOCS_HOME} (HTTP {status}) — check by hand"], []
    current = (int(match[1]), int(match[2]))

    notes = [f"skills are written for Cribl {written_for[0]}.{written_for[1]}; docs serve {current[0]}.{current[1]}"]
    if current > written_for:
        files = sorted(stamps[written_for])
        listed = ", ".join(f"`{f}`" for f in files[:8]) + (" …" if len(files) > 8 else "")
        return [f"Cribl {current[0]}.{current[1]} is out — review the release notes and update the skills that say "
                f"{written_for[0]}.{written_for[1]}: {listed}"], notes
    return [], notes


def check_links(skill_dirs: list[Path]) -> tuple[list[str], list[str]]:
    where: dict[str, str] = {}
    for directory in skill_dirs:
        for path in text_files(directory):
            for url in URL_RE.findall(path.read_text(errors="replace")):
                url = url.rstrip(".,;:")
                if any(c in url for c in "{}*$") or url.rstrip("/") == "https://docs.cribl.io":
                    continue  # templates and the bare host
                where.setdefault(url, str(path.relative_to(ROOT)))

    def probe(url: str) -> str | None:
        status, final, body = fetch(url)
        if status == 0:
            status, final, body = fetch(url)  # one retry for transient network errors
        if status == 200 and not SOFT_404_RE.search(body):
            return None
        # The docs host answers a missing page with 403 (or 200) and its "404 Page not found" body.
        if SOFT_404_RE.search(body):
            reason = "page not found"
        else:
            reason = "network error" if status == 0 else f"HTTP {status}"
        return f"{reason}: {url} (in `{where[url]}`)"

    with ThreadPoolExecutor(max_workers=8) as pool:
        broken = [r for r in pool.map(probe, sorted(where)) if r]
    return broken, [f"{len(where)} distinct docs.cribl.io URLs checked"]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    parser.add_argument("--report", type=Path, help="also write the Markdown report here")
    parser.add_argument("--no-network", action="store_true", help="skip the docs-version and link checks")
    args = parser.parse_args()

    try:
        plugins = local_plugins()
    except (OSError, json.JSONDecodeError) as err:
        print(f"cannot read marketplace.json: {err}", file=sys.stderr)
        return 2

    report = Report()
    for entry in plugins:
        report.add(f"Release — {entry['name']}", *check_release(entry))

    skill_dirs = [ROOT / p["source"].removeprefix("./") / "skills" for p in plugins]
    skill_dirs = [d for d in skill_dirs if d.is_dir()]
    if args.no_network:
        report.add("Docs", [], ["skipped (--no-network)"])
    else:
        report.add("Cribl version", *check_docs_version(skill_dirs))
        report.add("Doc links", *check_links(skill_dirs))

    text = report.markdown()
    print(text, end="")
    if args.report:
        args.report.write_text(text)
    return 1 if report.findings else 0


if __name__ == "__main__":
    sys.exit(main())
