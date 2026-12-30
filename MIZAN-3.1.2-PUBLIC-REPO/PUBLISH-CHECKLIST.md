# Public release checklist

## Before the first push

- [ ] Create the GitHub repository `MIZAN-Research` as **Public**. Do not initialize it with another README, license, or `.gitignore`; this package already contains them.
- [ ] Upload the contents of this directory to the repository root (not the containing ZIP folder).
- [ ] Confirm that the root `README.md`, `LICENSE`, `SECURITY.md`, `CONTRIBUTING.md`, `.github/`, `scripts/`, `tests/`, and `mizan-universal-research/` are visible.
- [ ] Confirm that no evaluator archive, `ANSWER-KEY.md`, scoring key, API key, `.env`, private result, or holdout fixture was uploaded.
- [ ] Check the `quality` workflow completed successfully for the default branch.

## Repository settings

- [ ] In **Settings → Advanced Security**, enable **Private vulnerability reporting**. This allows security researchers to disclose issues privately.
- [ ] Enable secret scanning and push protection when available for this repository/account. Do not rely on `.gitignore` as a substitute for secret scanning.
- [ ] Protect the default branch: require pull requests and a passing `quality` workflow before merge; block force pushes and deletion.
- [ ] Review who has write/admin access. Keep the evaluator and hidden holdout set in a separate private location.

## License

- [x] Apache-2.0 selected for project-owned MIZAN materials.
- [x] The complete Apache License 2.0 text is in `LICENSE`; Skill metadata uses `Apache-2.0`.
- [ ] Before publication, the rights holder should confirm ownership and any third-party terms for every included text, code, fixture, and asset. Apache-2.0 does not override separate third-party licenses or grant project trademark rights.

## Versioned release

- [ ] Confirm the Skill validator, tests, public-repository checker, and ZIP parity pass.
- [ ] Create a Git tag matching `MIZAN_VERSION` (for this package: `v3.1.2`).
- [ ] Attach only the installable Skill ZIP to the public GitHub Release.
- [ ] Keep `MIZAN-EVALUATOR.zip`, `ANSWER-KEY.md`, scoring materials, and hidden holdout prompts private.
- [ ] Publish SHA-256 for the public Skill ZIP and keep the evaluator hash private.
