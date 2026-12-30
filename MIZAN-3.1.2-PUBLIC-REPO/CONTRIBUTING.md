# Contributing to MIZAN

Thank you for helping identify problems. Please keep reports precise, reproducible, and evidence-based.

## Contribution terms

MIZAN project materials are licensed under Apache-2.0. By intentionally submitting a contribution for inclusion, you agree that it is submitted under the Apache License, Version 2.0, as described in Section 5. If a submission is not intended to be a contribution, clearly mark it **Not a Contribution** in writing before submitting it.

Submit only material that you created or are authorized to contribute. Do not submit copied third-party text, datasets, images, proprietary material, credentials, personal information, or content whose license is incompatible or unclear. Identify third-party dependencies and included assets with their source and license.

A contribution may be revised or declined if it does not meet the project requirements, tests, security standards, or licensing rules.

## Issue reports

Include the MIZAN version, host/product surface, relevant file, exact reproduction steps, expected result, observed result, and any evidence needed to verify the report. Separate observed facts from inference. Do not place vulnerabilities or secrets in public issues; follow `SECURITY.md`.

## Maintainer checks

Changes prepared by the maintainer must pass:

1. `python mizan-universal-research/scripts/validate_package.py mizan-universal-research`
2. `python -B -m unittest discover -s mizan-universal-research/tests -v`
3. `python scripts/check_public_repo.py`
4. `python -B -m unittest discover -s tests -v`
5. A refreshed SHA-256 manifest and a validated Skill ZIP.

Public fixtures must remain synthetic and must not contain answer keys, expected model responses, scoring rubrics intended for the private holdout, API keys, or real personal data.
