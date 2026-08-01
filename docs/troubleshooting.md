# Troubleshooting

The tools fail closed: an error normally means no output was written.

| Message or symptom | Meaning | Safe response |
| --- | --- | --- |
| `Input does not start with <ROMFILE>` | Wrong file or unsupported wrapper | Re-download the configuration; do not rename a firmware file |
| `Expected exactly one <Account> section` | Unsupported or ambiguous layout | Stop and open a redacted issue without attaching the file |
| `found 0` for username | Username does not exactly match an account entry | Use the username that already logs in; do not guess passwords |
| `found 2` for username | Duplicate/ambiguous account | Stop; the tool will not choose for you |
| `exactly one display_mask` | Missing or duplicate permission field | Stop; do not hand-edit an unfamiliar structure |
| `Output already exists` | Overwrite protection worked | Choose a new filename or move the old output privately |
| `Requested state is already present` | Selected account already has the full mask | No patch is necessary |
| Verification reports unrelated differences | Output was altered beyond the allowed field | Do not upload it; create a fresh output from the untouched backup |
| Router page is unreachable after restore | Address or local configuration changed | Follow [rollback.md](rollback.md) |

Do not post a live romfile to obtain support. Provide only the exact error text,
tool version/commit, model label and firmware version.

