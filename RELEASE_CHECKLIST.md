# Release checklist

Complete every item before copying this project into a fresh public repository.

## Automated checks

- [ ] Run `python -m unittest discover -s tests -v`.
- [ ] Run `python scripts/audit_release.py`.
- [ ] Confirm the GitHub Actions matrix is green.
- [ ] Confirm `git status --short` is empty.

## Privacy and scope

- [ ] No firmware, romfile, dump, log, archive or subscriber data is present.
- [ ] Screenshots contain no credentials, device identifiers or provider URLs.
- [ ] Documentation remains provider-neutral and authorization-only.
- [ ] Only synthetic data appears in tests and examples.

## Clean public repository

- [ ] Rename and retain the private development repository as a private archive.
- [ ] Create a new empty public repository; do not change the private repository's
      visibility.
- [ ] Copy only the audited release tree, excluding `.git` and local caches.
- [ ] Create one clean initial commit and inspect its complete file list.
- [ ] Re-run tests and the release audit from a fresh clone.
- [ ] Create the first release tag only after the fresh-clone checks pass.
- [ ] Confirm `VERSION`, `CITATION.cff`, `CHANGELOG.md` and release notes all
      identify the same release.

Do not publish if ownership or authorization for the test hardware is unclear.
