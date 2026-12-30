# MIZAN — Universal Research & Reasoning

**Current package:** 3.1.2  
**Installable Skill directory:** [`mizan-universal-research/`](mizan-universal-research/)

MIZAN is a portable Agent Skill for evidence-led research, source verification, causal and quantitative reasoning, specialist-domain analysis, and concise synthesis. It is a research workflow: it does not create tools, credentials, database access, professional authority, or platform capabilities that the host does not provide.

## Install

Use the Skill folder containing `SKILL.md` (`mizan-universal-research/`) with the host's current native Skills workflow where supported. Platform setup and account availability vary; start with the [compatibility guide](mizan-universal-research/COMPATIBILITY.md) and the relevant adapter.

## Quality checks

Local checks (Python 3.10+):

```bash
python mizan-universal-research/scripts/validate_package.py mizan-universal-research
python -B -m unittest discover -s mizan-universal-research/tests -v
python scripts/check_public_repo.py
python -B -m unittest discover -s tests -v
```

The included GitHub Actions workflow is configured to run package validation and tests for Python 3.10, 3.12, and 3.14 on pushes and pull requests; it will execute after the repository is created and pushed. Action references are pinned to full commit SHAs and the workflow requests read-only repository permissions.

## Public tests vs. private evaluation

The 20 JSON fixtures in the Skill package are synthetic public smoke/regression prompts. The public repository deliberately excludes the evaluator directory, answer key, scoring key, and private holdout tests. Public prompts alone cannot establish that a model follows MIZAN reliably. Keep a separate private holdout set for unbiased evaluation and do not place evaluator answers in the model context.

## Security

See [SECURITY.md](SECURITY.md). Enable GitHub private vulnerability reporting in repository settings after creation.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a contribution. Contributions are welcome under the terms described in `CONTRIBUTING.md`.

## License

MIZAN project materials owned or controlled by the project are licensed under **Apache-2.0**. See [`LICENSE`](LICENSE). The license does not relicense third-party material that is separately identified or governed by its own terms. The Apache License does not grant permission to use project trademarks or branding beyond the permissions stated in the license.

## Release process

Use [`PUBLISH-CHECKLIST.md`](PUBLISH-CHECKLIST.md) before publishing a new public release. Only the installable Skill package belongs in public release assets; keep evaluator materials private.
