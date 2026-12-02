#!/usr/bin/env python3
"""Consistency checks for the showcase READMEs.

Checks, without network access:
  * README.md and README.fr.md have the same number of level-2 sections
    and point to the same relative files (images, diagrams);
  * every relative link or image (e.g. docs/img/x.png) points to a file in the repo;
  * no private data patterns (e-mail addresses, home directories, IPv4 addresses)
    in any tracked text file (tests excluded, they hold fake samples).

With --online, it also requests every http(s) link and reports non-2xx/3xx answers.

Exit code 0 when everything passes, 1 otherwise.
"""
from __future__ import annotations

import argparse
import subprocess
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
READMES = ("README.md", "README.fr.md")

LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)\)|<(https?://[^>\s]+)>|(?:src|href)=\"([^\"]+)\"")
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@(?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,}")
HOME_RE = re.compile(r"(/home/[a-z]|/Users/[A-Za-z]|[A-Z]:\\\\Users)")
IPV4_RE = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")


def links(text: str) -> list[str]:
    found = []
    for m in LINK_RE.finditer(text):
        url = next(g for g in m.groups() if g)
        found.append(url)
    return found


def sections(text: str) -> list[str]:
    return [line for line in text.splitlines() if line.startswith("## ")]


TEXT_SUFFIXES = {".md", ".py", ".yml", ".yaml", ".json", ".svg", ".txt", ".toml", ".cfg", ""}
SAMPLE_EMAIL = re.compile(r"@(example\.(com|org)|users\.noreply\.github\.com)$")


def private_data(name: str, text: str) -> list[str]:
    errors = []
    for pattern, label in ((EMAIL_RE, "e-mail address"), (HOME_RE, "local path"), (IPV4_RE, "IPv4 address")):
        for m in pattern.finditer(text):
            if label == "e-mail address" and SAMPLE_EMAIL.search(m.group(0)):
                continue
            errors.append(f"{name}: {label} found: {m.group(0)}")
    return errors


def tracked_files(root: Path) -> list[Path]:
    try:
        out = subprocess.run(["git", "ls-files"], cwd=root, capture_output=True, text=True, check=True).stdout
        return [root / line for line in out.splitlines() if line]
    except (OSError, subprocess.CalledProcessError):
        return [p for p in root.rglob("*") if p.is_file() and ".git" not in p.parts]


def relative_targets(text: str) -> set[str]:
    return {u.split("#")[0] for u in links(text) if not u.startswith(("http://", "https://", "mailto:", "#"))}


def check_files(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    texts = {}
    for name in READMES:
        path = root / name
        if not path.is_file():
            errors.append(f"{name}: missing")
            continue
        texts[name] = path.read_text(encoding="utf-8")

    if len(texts) == 2:
        en, fr = (sections(texts[n]) for n in READMES)
        if len(en) != len(fr):
            errors.append(f"section count differs: README.md has {len(en)}, README.fr.md has {len(fr)}")
        en_t, fr_t = (relative_targets(texts[n]) - set(READMES) for n in READMES)
        for target in sorted(en_t ^ fr_t):
            errors.append(f"relative link {target} is in only one README")

    for name, text in texts.items():
        for url in links(text):
            if url.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = (root / url.split("#")[0]).resolve()
            if not target.exists():
                errors.append(f"{name}: broken relative link {url}")

    for path in tracked_files(root):
        rel = path.relative_to(root)
        if rel.parts[0] == "tests" or path.suffix not in TEXT_SUFFIXES or not path.is_file():
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        errors += private_data(str(rel), text)
    return errors


def check_online(root: Path = ROOT, timeout: float = 20.0) -> list[str]:
    errors: list[str] = []
    seen: set[str] = set()
    for name in READMES:
        path = root / name
        if not path.is_file():
            continue
        for url in links(path.read_text(encoding="utf-8")):
            if not url.startswith(("http://", "https://")) or url in seen:
                continue
            seen.add(url)
            req = urllib.request.Request(url, headers={"User-Agent": "readme-link-check"})
            try:
                with urllib.request.urlopen(req, timeout=timeout) as resp:
                    status = resp.status
            except urllib.error.HTTPError as exc:
                status = exc.code
            except Exception as exc:  # network failure
                errors.append(f"{url}: {exc.__class__.__name__}: {exc}")
                continue
            # LinkedIn answers 999 or 429 to automated clients; it is not a dead link.
            if "linkedin.com" in url and status in (429, 999):
                print(f"WARN {url}: HTTP {status} (LinkedIn blocks automated clients)")
                continue
            if status >= 400:
                errors.append(f"{url}: HTTP {status}")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--online", action="store_true", help="also request every http(s) link")
    args = parser.parse_args(argv)
    errors = check_files()
    if args.online:
        errors += check_online()
    for err in errors:
        print(f"FAIL {err}")
    if not errors:
        print("OK")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
