# MIZAN 3.1.1 — Release notes

This is a patch release focused on release engineering, reproducibility, and maintenance safety. The research workflow and its 20 public synthetic fixtures are unchanged in scope.

## Changes

- Version checking is now derived from `MIZAN_VERSION` and checks consistency with the Skill frontmatter, title, and README.
- The optional compatibility monitor identifies itself using the package's current version.
- `.gitignore` now excludes common local environments, caches, secret files, and local result output while preserving committed fixtures and documentation.
- The public repository includes contribution and security policies, a minimal-permission CI workflow with SHA-pinned actions, and a repository release checklist.
- Evaluator and answer-key content remains private and excluded from the public archive.

## Compatibility

The package continues to target Python 3.10+ for its optional maintainer scripts. CI exercises Python 3.10, 3.12, and 3.14.

## License

No open-source license has been selected. Do not infer reuse permissions from public repository visibility.

## Historical reports

`AUDIT-REPORT-AR.md` records the 3.1.0 audit. `VALIDATION-REPORT.md` and `TEST-RESULTS.md` are refreshed for this 3.1.1 package after the final local run.
