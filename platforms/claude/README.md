# MIZAN 3.1.3 for Claude

MIZAN is a reusable research, evidence-verification, and critical-reasoning Agent Skill. This distribution is packaged specifically for Claude.

## Download

[Download MIZAN-3.1.3-CLAUDE.zip](./MIZAN-3.1.3-CLAUDE.zip)

**SHA-256**

`83d59cbc1a5ecaa312b32065d5e94d700eac335c78f70ebbe81c51e4e5532d37`

## Package contents

- Shared MIZAN research workflow and specialist protocols.
- Reusable research templates and public synthetic test fixtures.
- Claude adapter: `mizan-universal-research/adapters/CLAUDE.md`.
- Compatibility and user guidance.

## Installation

### Claude app (claude.ai)

1. Confirm that custom Skills are available for your account and enable Code execution and file creation where required.
2. Open **Customize → Skills** (the label or location can vary with product UI changes).
3. Choose the option to create or upload a custom Skill.
4. Upload `MIZAN-3.1.3-CLAUDE.zip`.
5. Enable the Skill and verify that it appears in your Skills list.

Account eligibility can vary. The presence of this ZIP does not guarantee that the upload option is available on every plan or workspace.

### Claude Code

Extract the archive and copy the `mizan-universal-research` folder to one of these locations:

- User-wide: `~/.claude/skills/mizan-universal-research/`
- Project-specific: `.claude/skills/mizan-universal-research/`

Refresh the Claude Code session if the Skill does not appear.

## Using MIZAN

Ask the host AI to research a question, verify sources, compare alternatives, or critically examine an argument. Invoke **MIZAN** or **mizan-universal-research** explicitly when the host supports Skill invocation.

## Compatibility and limitations

Claude custom Skills ZIP upload and Claude Code folder-based Skills are separate installation surfaces. Native Skill availability, interface labels, account eligibility, permissions, and supported upload formats can change. Check the current product interface and official documentation before installation.

MIZAN does not independently provide internet access, API credentials, subscriptions, paid databases, or tools that the host AI does not already have. Its effectiveness depends on the underlying model, enabled tools, accessible sources, and execution quality.

For general project information, see the [main repository README](../../README.md).
