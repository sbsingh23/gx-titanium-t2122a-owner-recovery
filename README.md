# GX Titanium 2122A Owner Recovery

Bring a reset-restricted GX Titanium 2122A back into useful owner-controlled
service without distributing proprietary firmware or ISP credentials.

> **Status:** Version 1.0.0. Menu recovery was reproduced on a GX Titanium 2122A
> and verified by downloading the live configuration again after reboot. Other
> hardware or firmware revisions are not yet confirmed.

## What this project solves

Some ISP-provisioned GX Titanium 2122A units retain a working web interface
after factory reset but hide administrative pages such as LAN-IP and DHCP
configuration. The pages are present in the firmware; the active web account's
`display_mask` controls whether their menu groups are visible.

This project provides offline tools that:

1. read a romfile downloaded from **your own router**;
2. set only the selected account's menu mask to the full known mask;
3. write a separate output file without overwriting the backup; and
4. prove that no bytes changed outside the explicitly allowed field.

## Verified result

Before recovery, the tested account exposed only a limited set of network
menus. After recovery it exposed:

- WAN and binding
- LAN IPv4/IPv6
- DHCP server, relay, pool and lease controls
- WLAN and WLAN5G
- CWMP, QoS, time and routing pages

The recovery changes only the selected account's menu-visibility field to:

```text
display_mask="FF FF FF FF FF FF FF FF FF"
```

Menu recovery does **not** require modifying or redistributing firmware.

## Before and after evidence

The tested account initially exposed only a restricted network-menu set:

![Restricted menu before owner recovery](images/before-limited-menu.png)

After changing only that account's menu-visibility mask, the LAN and DHCP
controls became available:

![LAN and DHCP controls after owner recovery](images/after-lan-dhcp-unlocked.png)

Both images are authentic captures from the same test device. The before image
was tightly cropped to exclude unrelated provisioning fields. No interface was
reconstructed or generated. See [Evidence notes](docs/evidence.md).

## Safety first

- Use this only on hardware you own or are authorized to administer.
- Download and retain an untouched romfile before changing anything.
- Never upload a romfile from another subscriber or device.
- Never publish a live romfile: it may contain passwords, MAC addresses, serial
  numbers and ISP provisioning data.
- Do not interrupt power while the router writes configuration or firmware.
- These tools do not unlock an ISP optical network and do not provide LOID,
  PLOAM, PPPoE or other subscriber credentials.

Read [DISCLAIMER.md](DISCLAIMER.md) and [SECURITY.md](SECURITY.md) first.
Use the project only after checking [OWNERSHIP.md](OWNERSHIP.md).
Product names are used only for identification; see [NOTICE.md](NOTICE.md).

## Requirements

- Python 3.9 or newer
- No third-party Python packages
- No network access required by the scripts

Windows users can follow the illustrated command sequence in the
[Windows guide](docs/windows-guide.md).

## Step 1 — Obtain your own romfile

Log in to the router, then try the live configuration endpoint:

```text
http://192.168.1.1/romfile.cfg
```

If your router uses another management address, replace `192.168.1.1`.
Store the downloaded file privately and make an additional backup.

## Step 2 — Unlock the existing web account

Linux/macOS:

```bash
python3 scripts/patch_romfile.py \
  romfile-original.cfg romfile-unlocked.cfg \
  --username admin \
  --unlock-menus
```

Windows PowerShell:

```powershell
py scripts\patch_romfile.py `
  romfile-original.cfg romfile-unlocked.cfg `
  --username admin `
  --unlock-menus
```

Replace `admin` with the username that already works on your router. The tool
does not display or alter its password.

## Step 3 — Verify the output byte-for-byte

Linux/macOS:

```bash
python3 scripts/verify_romfile.py \
  romfile-original.cfg romfile-unlocked.cfg \
  --username admin \
  --allow-menu-unlock
```

Windows PowerShell:

```powershell
py scripts\verify_romfile.py `
  romfile-original.cfg romfile-unlocked.cfg `
  --username admin `
  --allow-menu-unlock
```

```text
Verification: PASS
No differences were found outside the allowed fields.
```

## Step 4 — Restore through the router UI

On the tested firmware, the direct upgrade page was:

```text
http://192.168.1.1/cgi-bin/upgrade.asp
```

Select the **romfile** radio option, not a firmware-image option. Upload the
new output and allow the router to finish writing and rebooting. Do not remove
power. Log in with the same existing username and password.

After success, download a fresh romfile and retain it as the known-good
recovery backup.

## Running the tests

```bash
python3 -m unittest discover -s tests -v
```

Tests use synthetic data only. No router configuration or firmware is included.

Run the repository-level publication audit as well:

```bash
python scripts/audit_release.py
```

It checks for prohibited artifacts, common privacy leaks, missing required files
and broken local documentation links. Before publication, complete the
[release checklist](RELEASE_CHECKLIST.md).

## Technical background

- [Investigation and root cause](docs/investigation.md)
- [Evidence notes](docs/evidence.md)
- [Hindi quick guide](docs/guide-hi.md)
- [Rollback and recovery](docs/rollback.md)
- [Windows guide](docs/windows-guide.md)
- [Troubleshooting](docs/troubleshooting.md)
- [Release checklist](RELEASE_CHECKLIST.md)
- [Release notes](RELEASE_NOTES.md)

## Project boundaries

This repository intentionally excludes:

- firmware binaries, patchers or flashing instructions
- real romfiles and flash dumps
- default or discovered credentials
- subscriber or ISP provisioning data
- instructions for unauthorized network access

## Contributing

Compatibility confirmations are welcome, but redact all identifiers before
posting. Include the model label, firmware version, which operation you tested,
and whether a post-reboot romfile confirmed persistence. See
[CONTRIBUTING.md](CONTRIBUTING.md).

For safe support requests, read [SUPPORT.md](SUPPORT.md). The issue form blocks
submission until the reporter confirms that no live configuration or credential
is attached.

## Credits

Created and verified by **Suryabhan Singh (`sbsingh23`)**, with substantial
research, analysis, code, documentation and testing assistance from
**ChatGPT by OpenAI**. See [ACKNOWLEDGMENTS.md](ACKNOWLEDGMENTS.md) for the
contribution record and verification boundaries.

## License

The original scripts and documentation in this repository are released under
the [MIT License](LICENSE). This license does not apply to vendor firmware,
router web assets or configuration data.
