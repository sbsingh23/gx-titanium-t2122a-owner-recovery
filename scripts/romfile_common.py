"""Shared byte-preserving helpers for GX/TCLinux romfiles."""

from __future__ import annotations

import hashlib
import re
from pathlib import Path


FULL_DISPLAY_MASK = b"FF FF FF FF FF FF FF FF FF"
ROMFILE_OPEN = b"<ROMFILE>"
ROMFILE_CLOSE = b"</ROMFILE>"
MAX_ROMFILE_SIZE = 16 * 1024 * 1024


class RomfileError(ValueError):
    """Raised when a romfile is unsafe or ambiguous to modify."""


def read_romfile(path: Path) -> bytes:
    data = path.read_bytes()
    if not data:
        raise RomfileError("Input is empty.")
    if len(data) > MAX_ROMFILE_SIZE:
        raise RomfileError(
            f"Input exceeds the {MAX_ROMFILE_SIZE // (1024 * 1024)} MiB safety limit."
        )
    if not data.startswith(ROMFILE_OPEN):
        raise RomfileError("Input does not start with <ROMFILE>.")
    if not data.rstrip().endswith(ROMFILE_CLOSE):
        raise RomfileError("Input does not end with </ROMFILE>.")
    return data


def section(data: bytes, name: bytes) -> tuple[int, int]:
    opening = b"<" + name + b">"
    closing = b"</" + name + b">"
    if data.count(opening) != 1 or data.count(closing) != 1:
        raise RomfileError(
            f"Expected exactly one {opening.decode()} section."
        )
    start = data.index(opening)
    end = data.index(closing, start) + len(closing)
    return start, end


def account_entry_pattern(username: str) -> re.Pattern[bytes]:
    if not username:
        raise RomfileError("Username must not be empty.")
    if any(ord(character) < 32 or ord(character) == 127 for character in username):
        raise RomfileError("Username must not contain control characters.")
    encoded = re.escape(username.encode("utf-8"))
    return re.compile(
        rb'<Entry\d+\b(?=[^>]*\busername="' + encoded + rb'")[^>]*>',
        re.DOTALL,
    )


def find_account_entry(data: bytes, username: str) -> tuple[int, int, bytes]:
    start, end = section(data, b"Account")
    matches = list(account_entry_pattern(username).finditer(data, start, end))
    if len(matches) != 1:
        raise RomfileError(
            f"Expected exactly one Account entry for username {username!r}; "
            f"found {len(matches)}."
        )
    match = matches[0]
    return match.start(), match.end(), match.group(0)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()
