#!/usr/bin/env python3
"""Verify that a patched romfile contains only explicitly allowed changes."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from patch_romfile import unlock_account
from romfile_common import RomfileError, read_romfile, sha256


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Compare an original and patched GX/TCLinux romfile."
    )
    parser.add_argument("original", type=Path)
    parser.add_argument("patched", type=Path)
    parser.add_argument("--username", required=True)
    parser.add_argument("--allow-menu-unlock", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if not args.allow_menu_unlock:
        print("Verification: FAIL — explicitly select --allow-menu-unlock", file=sys.stderr)
        return 2
    try:
        if args.original.resolve() == args.patched.resolve():
            raise RomfileError("Original and patched files must be different files.")
        original = read_romfile(args.original)
        patched = read_romfile(args.patched)

        expected = original
        expected, _ = unlock_account(expected, args.username)
        if expected != patched:
            raise RomfileError("Files differ outside the explicitly allowed fields.")

        print("Verification: PASS")
        print(f"Original SHA256: {sha256(original)}")
        print(f"Patched SHA256:  {sha256(patched)}")
        print("No differences were found outside the allowed fields.")
        return 0
    except (OSError, RomfileError) as exc:
        print(f"Verification: FAIL — {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
