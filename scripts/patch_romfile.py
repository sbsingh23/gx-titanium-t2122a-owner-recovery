#!/usr/bin/env python3
"""Create a byte-preserving GX/TCLinux web-menu recovery romfile."""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

from romfile_common import (
    FULL_DISPLAY_MASK,
    RomfileError,
    find_account_entry,
    read_romfile,
    sha256,
)


def unlock_account(data: bytes, username: str) -> tuple[bytes, bool]:
    start, end, entry = find_account_entry(data, username)
    pattern = re.compile(rb'\bdisplay_mask="([^"]*)"')
    matches = list(pattern.finditer(entry))
    if len(matches) != 1:
        raise RomfileError(
            "Target account must contain exactly one display_mask attribute."
        )
    current = matches[0].group(1)
    if current == FULL_DISPLAY_MASK:
        return data, False
    replacement = b'display_mask="' + FULL_DISPLAY_MASK + b'"'
    new_entry, count = pattern.subn(replacement, entry, count=1)
    if count != 1:
        raise RomfileError("Could not replace the target display_mask.")
    return data[:start] + new_entry + data[end:], True


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Patch your own GX/TCLinux romfile without overwriting it."
    )
    parser.add_argument("input", type=Path, help="untouched input romfile")
    parser.add_argument("output", type=Path, help="new patched romfile")
    parser.add_argument("--username", required=True, help="existing web username")
    parser.add_argument(
        "--unlock-menus",
        action="store_true",
        help="set only the selected account display_mask to the full mask",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if not args.unlock_menus:
        print("error: explicitly select --unlock-menus", file=sys.stderr)
        return 2

    try:
        if args.input.resolve() == args.output.resolve():
            raise RomfileError("Input and output must be different files.")
        if args.output.exists():
            raise RomfileError("Output already exists; refusing to overwrite it.")

        original = read_romfile(args.input)
        patched = original
        changes: list[str] = []

        if args.unlock_menus:
            patched, changed = unlock_account(patched, args.username)
            if changed:
                changes.append("selected account display mask")

        if patched == original:
            raise RomfileError("Requested state is already present; no output written.")

        flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
        descriptor = os.open(args.output, flags, 0o600)
        with os.fdopen(descriptor, "wb") as stream:
            stream.write(patched)

        print(f"Created: {args.output}")
        print(f"Size: {len(patched)} bytes")
        print(f"Changes: {', '.join(changes)}")
        print(f"Original SHA256: {sha256(original)}")
        print(f"Patched SHA256:  {sha256(patched)}")
        print("Credentials were not displayed or modified.")
        return 0
    except (OSError, RomfileError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
