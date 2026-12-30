# MIZAN 3.1.2 — Validation Report

## Scope

This report covers the 3.1.2 installable Skill tree, its public repository wrapper, and the generated Skill ZIP. The evaluator and answer key are not included in the public repository archive.

## Checks performed

- UTF-8 text, safe relative file paths, and one canonical `SKILL.md`.
- Frontmatter constraints and canonical semantic-version agreement across `MIZAN_VERSION`, Skill metadata, title, and README.
- Required file presence and relative Markdown link targets.
- Fixture JSON schema, 20 public scenarios, and the 14-dimension scoring rubric.
- SHA-256 manifest path safety, digest verification, and exact manifest coverage.
- ZIP member-name uniqueness, safe paths, no symlinks, size/ratio ceilings, CRC, exact file-set parity, and byte-for-byte tree/archive parity.
- Public repository boundary: required files, evaluator/answer-key exclusion, local credential-file rejection, Apache-2.0 license declaration, read-only workflow permissions, and full SHA-pinned GitHub Actions.
- YAML syntax and repository/Skill unit tests.

## Results

The exact local counts and commands are recorded in `TEST-RESULTS.md`. These reports are generated from the local run; they do not imply that GitHub Actions has run remotely.

## Security boundaries

`validate_package.py` remains offline and local-only. `check_compatibility.py` is separate and performs HTTPS requests only when a maintainer explicitly runs `--check`, restricting URLs and redirects to an allow-list of official documentation hosts. The public repository checker blocks known evaluator artifacts and common local credential-file names, but it is not a full secret scanner. Enable GitHub secret scanning and push protection when available, and review every commit before pushing.

## License scope

Apache-2.0 is selected for MIZAN project materials owned or controlled by the project. Separately identified third-party materials remain governed by their own terms. This packaging check does not constitute a legal audit of authorship or third-party rights.

## Known limitations

- GitHub Actions has not yet run remotely; local YAML parsing does not prove remote execution.
- No live OpenAI, Anthropic, or Gemini API calls were made in this release validation.
- No native ChatGPT, Gemini Apps, Claude.ai, or Claude Code Skill activation was tested.
- No browser/search/connector-enabled behavioral comparison was performed.
- The compatibility monitor detects HTTP/content changes and requires human semantic review.
