# Contributing

Thank you for helping document owner recovery for the GX Titanium 2122A.

## Safe compatibility report

Please include:

- exact model printed on the device label;
- firmware version shown in the UI;
- whether menu recovery was tested;
- patcher and verifier output with hashes optional; and
- whether the result persisted after reboot.

Never attach a romfile, firmware image, flash dump or unredacted screenshot.
Remove MAC addresses, serial numbers, usernames, passwords, LOID/PLOAM data,
PPPoE credentials and ISP management URLs.

## Code changes

Keep the tools dependency-free where practical. New patch operations must:

1. be explicitly requested on the command line;
2. fail on ambiguous structure;
3. preserve the input file;
4. have an independent verification rule; and
5. include synthetic automated tests.
