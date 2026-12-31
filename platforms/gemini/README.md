# MIZAN 3.1.3 for Google Gemini

MIZAN is a reusable research, evidence-verification, and critical-reasoning Agent Skill. This distribution is packaged specifically for Gemini.

## Download

[Download MIZAN-3.1.3-GEMINI.zip](./MIZAN-3.1.3-GEMINI.zip)

**SHA-256**

`984288a7f3da3fba7d224219a2428a6328cdc7f900c4b7ba717837add8ec9961`

## Package contents

- Shared MIZAN research workflow and specialist protocols.
- Reusable research templates and public synthetic test fixtures.
- Gemini adapter: `mizan-universal-research/adapters/GEMINI.md`.
- Compatibility and user guidance.

## Installation

1. Open the Gemini web app and confirm that **Skills** is available in your account.
2. Navigate to **Customize → Skills**.
3. Choose **Create** and then the available **Upload** option.
4. Upload `MIZAN-3.1.3-GEMINI.zip` if ZIP upload is offered by the current interface.
5. If the interface does not accept the archive, extract it and upload the supported Skill file(s) and references from the `mizan-universal-research` folder.
6. Enable the Skill and verify that it appears in your Skills list.

The documented local-file upload workflow is for the Gemini web app. Do not assume that mobile or Mac surfaces expose the same upload controls.

## Using MIZAN

Ask the host AI to research a question, verify sources, compare alternatives, or critically examine an argument. Invoke **MIZAN** or **mizan-universal-research** explicitly when the host supports Skill invocation.

## Compatibility and limitations

Do not assume internet-dependent scripts can run inside Gemini Apps Skills. Native Skill availability, interface labels, account eligibility, permissions, and supported upload formats can change. Check the current product interface and official documentation before installation.

MIZAN does not independently provide internet access, API credentials, subscriptions, paid databases, or tools that the host AI does not already have. Its effectiveness depends on the underlying model, enabled tools, accessible sources, and execution quality.

For general project information, see the [main repository README](../../README.md).
