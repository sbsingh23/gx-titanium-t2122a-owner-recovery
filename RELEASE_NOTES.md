# GX Titanium 2122A Owner Recovery 1.0.0

This is the first stable, provider-neutral release of the offline owner-recovery
tools.

## Included

- byte-preserving menu recovery for one explicitly selected existing account;
- independent verification that rejects every unrelated byte change;
- seven synthetic adversarial tests;
- Linux, macOS and Windows command examples;
- rollback, troubleshooting, evidence and ownership guidance;
- an offline pre-publication privacy, artifact and link audit; and
- a cross-platform GitHub Actions test matrix.

## Safety boundaries

This release contains no firmware, live configuration, discovered credential,
subscriber identifier or network-provisioning data. It does not modify firmware
or bypass optical-network authorization. Use it only on hardware you own or are
explicitly authorized to administer.

## Verification

Before restoring an output file, run both commands documented in the README:

```bash
python -m unittest discover -s tests -v
python scripts/audit_release.py
```

The recovery procedure was reproduced on one GX Titanium 2122A. Compatibility
with other hardware or firmware revisions is not claimed.

## Credits

Created and device-verified by Suryabhan Singh (`sbsingh23`), with substantial
collaborative research, analysis, code, documentation and testing assistance
from ChatGPT by OpenAI. The complete contribution statement is in
[ACKNOWLEDGMENTS.md](ACKNOWLEDGMENTS.md).
