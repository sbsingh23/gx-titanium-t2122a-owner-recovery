#!/usr/bin/env python3
"""Run repository-level checks before publishing a release."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKIP_PARTS = {".git", "__pycache__"}
FORBIDDEN_SUFFIXES = {".bin", ".cfg", ".rom", ".dump", ".log", ".zip"}
ISP_NAMES = ("exci" + "tel", "air" + "tel", "reli" + "ance", "ji" + "o")
MARKDOWN_LINK = re.compile(r"!?(?:\[[^\]]*\])\(([^)]+)\)")
MAC_ADDRESS = re.compile(r"(?i)(?<![0-9a-f])(?:[0-9a-f]{2}:){5}[0-9a-f]{2}(?![0-9a-f])")
PRIVATE_ASSIGNMENT = re.compile(
    r"(?i)(?:password|passwd|pppoe|ploid|loid|ploam|serial(?:number)?)\s*[=:]\s*"
    r"(?:['\"])?(?!<|redacted|example|none|n/?a)([^\s'\"<>]{3,})"
)


def repository_files() -> list[Path]:
    return sorted(
        path
        for path in ROOT.rglob("*")
        if path.is_file() and not any(part in SKIP_PARTS for part in path.parts)
    )


def is_external(target: str) -> bool:
    lowered = target.lower()
    return lowered.startswith(("http://", "https://", "mailto:", "#"))


def audit() -> list[str]:
    failures: list[str] = []
    files = repository_files()

    for path in files:
        relative = path.relative_to(ROOT)
        if path.suffix.lower() in FORBIDDEN_SUFFIXES:
            failures.append(f"forbidden artifact: {relative}")

        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue

        lowered = text.lower()
        if path != Path(__file__) and any(name in lowered for name in ISP_NAMES):
            failures.append(f"ISP-specific name: {relative}")
        if MAC_ADDRESS.search(text):
            failures.append(f"possible MAC address: {relative}")
        if PRIVATE_ASSIGNMENT.search(text):
            failures.append(f"possible credential/identifier value: {relative}")

        if path.suffix.lower() == ".md":
            for raw_target in MARKDOWN_LINK.findall(text):
                target = raw_target.strip().split("#", 1)[0]
                if not target or is_external(target):
                    continue
                candidate = (path.parent / target).resolve()
                try:
                    candidate.relative_to(ROOT.resolve())
                except ValueError:
                    failures.append(f"link escapes repository: {relative} -> {raw_target}")
                    continue
                if not candidate.exists():
                    failures.append(f"broken local link: {relative} -> {raw_target}")

    required = (
        "VERSION",
        "ACKNOWLEDGMENTS.md",
        "README.md",
        "LICENSE",
        "DISCLAIMER.md",
        "OWNERSHIP.md",
        "SECURITY.md",
        "NOTICE.md",
        "SUPPORT.md",
        "CITATION.cff",
        "RELEASE_NOTES.md",
    )
    for name in required:
        if not (ROOT / name).is_file():
            failures.append(f"missing required file: {name}")

    version_file = ROOT / "VERSION"
    citation_file = ROOT / "CITATION.cff"
    if version_file.is_file() and citation_file.is_file():
        version = version_file.read_text(encoding="utf-8").strip()
        if not re.fullmatch(r"\d+\.\d+\.\d+", version):
            failures.append("VERSION is not a semantic version")
        citation = citation_file.read_text(encoding="utf-8")
        if f"version: {version}" not in citation:
            failures.append("VERSION and CITATION.cff do not match")

    return failures


def main() -> int:
    failures = audit()
    if failures:
        print("Release audit: FAIL", file=sys.stderr)
        for failure in failures:
            print(f"- {failure}", file=sys.stderr)
        return 1
    print("Release audit: PASS")
    print("Checked forbidden artifacts, privacy patterns, required files and local links.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
