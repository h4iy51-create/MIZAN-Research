# Changelog

## 3.1.2 — 2026-12-30

### Changed
- Selected Apache License, Version 2.0, for project-owned MIZAN materials; added the complete canonical license text and changed Skill metadata to `Apache-2.0`.
- Updated README, contribution terms, licensing notes, and release checklist to reflect the selected license.
- Bumped the package version to 3.1.2 so the published archive and license state have a distinct, auditable release identity.

### Scope and limitations
- The license applies only to material the project has the right to license; separately identified third-party material remains subject to its own terms.
- The evaluator, answer key, scoring materials, and private holdout cases remain excluded from the public repository.
- This is a licensing and release-engineering update; it does not claim new live-model or native-platform behavioral testing.

## 3.1.1 — 2026-12-30

### Changed
- Replaced the validator's hard-coded `3.1.0` check with a semantic-version consistency check across `MIZAN_VERSION`, Skill metadata, the Skill title, and README.
- Made the optional compatibility monitor's User-Agent read the package version rather than embedding a stale release number.
- Tightened ignore rules for local environments, secrets, caches, and generated outputs without ignoring source fixtures.
- Clarified that public fixtures are smoke/regression inputs and that private evaluator materials must remain outside the public repository.
- Added a public-repository release wrapper with minimal-permission CI, pinned GitHub Actions, contribution/security policies, and release checks.

### Security and release boundary
- No new network behavior was added to normal Skill use or the package validator.
- No open-source license was selected; the reserved-rights status remains explicit and unresolved pending the rights holder's choice.
- The evaluator, answer key, scoring key, and hidden holdout cases are not part of the public repository archive.

## 3.1.0 — 2026-12-30

### Added
- Dedicated Islamic studies, medicine/health, law/regulation, and software/cybersecurity protocols.
- Operational protocols for large files/context management, security/privacy, and offline/tool failure.
- Optional official-documentation change monitor with explicit network opt-in.
- Twenty deterministic synthetic fixtures, including the fourteen requested new behavioral cases.
- Separate evaluator package with API-based test runner, scoring template, and isolated answer key.
- License-status notice and ASCII-only file naming.

### Changed
- Reduced the root SKILL.md and converted it to progressive disclosure; it remains the single source of truth.
- Centralized the benchmark protocol, evaluation rubric, and fixtures in the installable Skill package; evaluator reads them from the supplied Skill directory instead of duplicating them.
- Rebuilt the offline validator with path traversal, symlink, archive-size, manifest, and package-parity checks.
- Clarified structural, operational, and behavioral compatibility separately.
- Updated adapters and documentation to preserve common evidence, safety, privacy, and citation requirements.

### Removed
- Duplicate root/nested SKILL.md, duplicate benchmark files and fixture copies, evaluator key from the install package, and non-ASCII filename.

### Validation boundary
- Automated unit tests and package checks are recorded in `TEST-RESULTS.md`.
- No cross-platform native Skill activation or behavior is claimed without live platform runs.
