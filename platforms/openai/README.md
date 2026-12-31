# MIZAN 3.1.3 for OpenAI — ChatGPT and Codex

MIZAN is a reusable research, evidence-verification, and critical-reasoning Agent Skill. This distribution is packaged specifically for Openai.

## Download

[Download MIZAN-3.1.3-OPENAI.zip](./MIZAN-3.1.3-OPENAI.zip)

**SHA-256**

`3ef6d2d178ccce21a4a8a30a25ac2e8109477e7d4ac47b72387a39c95d286f35`

## Package contents

- Shared MIZAN research workflow and specialist protocols.
- Reusable research templates and public synthetic test fixtures.
- OpenAI adapter: `mizan-universal-research/adapters/GPT.md`. Codex/OpenAI configuration: `mizan-universal-research/agents/openai.yaml`.
- Compatibility and user guidance.

## Installation

### Codex

1. Extract the ZIP.
2. Copy the `mizan-universal-research` folder into your user Skills directory:
   `$HOME/.agents/skills/mizan-universal-research/`
3. Alternatively, place it inside a project at:
   `.agents/skills/mizan-universal-research/`
4. Refresh or restart the Codex session if the Skill is not detected.

### ChatGPT

Native Skills availability depends on the ChatGPT product surface, workspace type, and account eligibility. When a Skills manager is available, add the extracted Skill through that workflow. If it is not available, use the contents of `SKILL.md` and relevant references as project or conversation instructions; this is a manual adaptation, not native Skill installation.

Do not assume Codex folder-based Skills and ChatGPT's native Skills manager use the same installation mechanism.

## Using MIZAN

Ask the host AI to research a question, verify sources, compare alternatives, or critically examine an argument. Invoke **MIZAN** or **mizan-universal-research** explicitly when the host supports Skill invocation.

## Compatibility and limitations

Standalone Skills availability in ChatGPT differs by product surface and workspace; Codex has its own folder-based installation path. Native Skill availability, interface labels, account eligibility, permissions, and supported upload formats can change. Check the current product interface and official documentation before installation.

MIZAN does not independently provide internet access, API credentials, subscriptions, paid databases, or tools that the host AI does not already have. Its effectiveness depends on the underlying model, enabled tools, accessible sources, and execution quality.

For general project information, see the [main repository README](../../README.md).
