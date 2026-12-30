# MIZAN Universal Research — 3.1.2

Portable Agent Skill for evidence-led research, source verification, causal and quantitative reasoning, specialist-domain analysis, and concise synthesis.

## What is included

- `SKILL.md`: the canonical entry point; supporting references are loaded progressively.
- `adapters/`: GPT/Codex, Gemini, and Claude host guidance.
- `protocols/`: operational and specialist research playbooks.
- `templates/`: evidence ledger, source register, research brief, and forecast log.
- `tests/fixtures/`: 20 synthetic behavioral prompts. These are public smoke/regression inputs, not the private evaluator answer key or a hidden holdout set.
- `scripts/validate_package.py`: offline package, path, archive, fixture, and SHA-256 manifest validation.
- `scripts/check_compatibility.py`: optional maintainer-only HTTPS checker; network access requires the explicit `--check` flag and is restricted to an allow-list of official documentation hosts.
- `compatibility/`: source inventory and local change-detection state.

## Installation

Install the directory containing `SKILL.md` (`mizan-universal-research`) using the host's current native Skills workflow where supported. Setup, surface availability, and account eligibility differ; consult `COMPATIBILITY.md` and the relevant file in `adapters/`.

## Validate locally

```bash
python scripts/validate_package.py
python -B -m unittest discover -s tests -v
```

The validator is local-only: it does not access the network or launch subprocesses. The compatibility checker does not make network requests unless explicitly invoked with `--check`.

## Evaluation and privacy boundary

This public Skill repository intentionally excludes the evaluator package, answer key, scoring answers, and any private holdout cases. The public fixtures are useful for smoke/regression checks but are not a substitute for a private evaluation set. Keep evaluator materials outside this repository and outside the model context during testing.

The separate evaluator's direct-API harness requires explicit `--allow-network`; it is text-only unless a platform-specific tool-enabled harness is separately configured. It does not prove native Skill activation or browser/tool behavior.

## License

MIZAN project materials owned or controlled by the project are licensed under Apache-2.0. See `LICENSE.md` in this directory and the complete repository-root `LICENSE` file. This does not relicense third-party material that is separately identified or governed by its own terms.
