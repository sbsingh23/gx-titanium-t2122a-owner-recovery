from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PATCHER = ROOT / "scripts" / "patch_romfile.py"
VERIFIER = ROOT / "scripts" / "verify_romfile.py"


SAMPLE = b'''<ROMFILE>\n<Sys>\n<Entry CPUClass="EN7528" IPProtocolVersion="3" />\n</Sys>\n<Account>\n<Entry0 Active="Yes" username="owner" web_passwd="REDACTED" display_mask="0F 00 0F 18 00 00 00 00 00" Logged="0" />\n</Account>\n</ROMFILE>\n'''


class RomfileToolTests(unittest.TestCase):
    def run_command(self, *args: object) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, *map(str, args)],
            text=True,
            capture_output=True,
            check=False,
        )

    def test_unlock_then_verify(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            original = Path(directory) / "original.cfg"
            patched = Path(directory) / "patched.cfg"
            original.write_bytes(SAMPLE)

            result = self.run_command(
                PATCHER,
                original,
                patched,
                "--username",
                "owner",
                "--unlock-menus",
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            output = patched.read_bytes()
            self.assertIn(b'display_mask="FF FF FF FF FF FF FF FF FF"', output)
            self.assertNotEqual(SAMPLE, output)

            verified = self.run_command(
                VERIFIER,
                original,
                patched,
                "--username",
                "owner",
                "--allow-menu-unlock",
            )
            self.assertEqual(verified.returncode, 0, verified.stderr)

    def test_refuses_in_place_and_ambiguous_account(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            original = Path(directory) / "original.cfg"
            original.write_bytes(SAMPLE)
            in_place = self.run_command(
                PATCHER,
                original,
                original,
                "--username",
                "owner",
                "--unlock-menus",
            )
            self.assertNotEqual(in_place.returncode, 0)
            self.assertEqual(original.read_bytes(), SAMPLE)

            ambiguous = Path(directory) / "ambiguous.cfg"
            ambiguous.write_bytes(SAMPLE.replace(b"</Account>", SAMPLE[SAMPLE.index(b"<Entry0"):SAMPLE.index(b"</Account>")] + b"</Account>"))
            output = Path(directory) / "out.cfg"
            result = self.run_command(
                PATCHER,
                ambiguous,
                output,
                "--username",
                "owner",
                "--unlock-menus",
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(output.exists())

    def test_verifier_rejects_unrelated_change(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            original = Path(directory) / "original.cfg"
            patched = Path(directory) / "patched.cfg"
            original.write_bytes(SAMPLE)
            result = self.run_command(
                PATCHER,
                original,
                patched,
                "--username",
                "owner",
                "--unlock-menus",
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            patched.write_bytes(
                patched.read_bytes().replace(b'CPUClass="EN7528"', b'CPUClass="TAMPER"')
            )
            verified = self.run_command(
                VERIFIER,
                original,
                patched,
                "--username",
                "owner",
                "--allow-menu-unlock",
            )
            self.assertNotEqual(verified.returncode, 0)
            self.assertIn("outside the explicitly allowed fields", verified.stderr)

    def test_refuses_wrong_username_and_existing_output(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            original = Path(directory) / "original.cfg"
            output = Path(directory) / "output.cfg"
            original.write_bytes(SAMPLE)
            output.write_bytes(b"KEEP")

            wrong_user = self.run_command(
                PATCHER,
                original,
                Path(directory) / "wrong-user.cfg",
                "--username",
                "missing",
                "--unlock-menus",
            )
            self.assertNotEqual(wrong_user.returncode, 0)

            collision = self.run_command(
                PATCHER,
                original,
                output,
                "--username",
                "owner",
                "--unlock-menus",
            )
            self.assertNotEqual(collision.returncode, 0)
            self.assertEqual(output.read_bytes(), b"KEEP")

    def test_refuses_malformed_and_duplicate_mask(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            malformed = Path(directory) / "malformed.cfg"
            malformed.write_bytes(b"not a romfile")
            malformed_result = self.run_command(
                PATCHER,
                malformed,
                Path(directory) / "malformed-output.cfg",
                "--username",
                "owner",
                "--unlock-menus",
            )
            self.assertNotEqual(malformed_result.returncode, 0)

            duplicate = Path(directory) / "duplicate-mask.cfg"
            duplicate.write_bytes(
                SAMPLE.replace(
                    b' display_mask="0F 00 0F 18 00 00 00 00 00"',
                    b' display_mask="LIMITED" display_mask="SECOND"',
                )
            )
            duplicate_result = self.run_command(
                PATCHER,
                duplicate,
                Path(directory) / "duplicate-output.cfg",
                "--username",
                "owner",
                "--unlock-menus",
            )
            self.assertNotEqual(duplicate_result.returncode, 0)

    def test_refuses_already_unlocked_without_writing(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            original = Path(directory) / "unlocked.cfg"
            output = Path(directory) / "output.cfg"
            original.write_bytes(
                SAMPLE.replace(
                    b"0F 00 0F 18 00 00 00 00 00",
                    b"FF FF FF FF FF FF FF FF FF",
                )
            )
            result = self.run_command(
                PATCHER,
                original,
                output,
                "--username",
                "owner",
                "--unlock-menus",
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(output.exists())

    def test_verifier_requires_permission_and_distinct_files(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            original = Path(directory) / "original.cfg"
            original.write_bytes(SAMPLE)

            no_permission = self.run_command(
                VERIFIER,
                original,
                original,
                "--username",
                "owner",
            )
            self.assertEqual(no_permission.returncode, 2)
            self.assertIn("explicitly select", no_permission.stderr)

            same_path = self.run_command(
                VERIFIER,
                original,
                original,
                "--username",
                "owner",
                "--allow-menu-unlock",
            )
            self.assertNotEqual(same_path.returncode, 0)
            self.assertIn("must be different", same_path.stderr)


if __name__ == "__main__":
    unittest.main()
