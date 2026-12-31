# MIZAN 3.1.3 — Platform-specific distributions

Choose the package for the AI environment where you intend to use MIZAN. Each platform has a dedicated page and a matching ZIP archive.

| Platform | Dedicated page | Download |
|---|---|---|
| Claude | [Installation and details](platforms/claude/README.md) | [CLAUDE ZIP](platforms/claude/MIZAN-3.1.3-CLAUDE.zip) |
| Gemini | [Installation and details](platforms/gemini/README.md) | [GEMINI ZIP](platforms/gemini/MIZAN-3.1.3-GEMINI.zip) |
| OpenAI — ChatGPT and Codex | [Installation and details](platforms/openai/README.md) | [OPENAI ZIP](platforms/openai/MIZAN-3.1.3-OPENAI.zip) |

## Platform-specific files

- Claude: `adapters/CLAUDE.md`
- Gemini: `adapters/GEMINI.md`
- OpenAI: `adapters/GPT.md` and `agents/openai.yaml`

Each package includes the shared methodology, 15 research protocols, reusable templates, and public test fixtures. Only the platform adapter/configuration is specialized.

## Compatibility boundary

Native Skill availability, supported upload formats, installation workflows, account eligibility, permissions, and tool access vary by product surface. Review the dedicated platform page and the project's compatibility guide before installation.

MIZAN is a research methodology. It does not grant web access, subscriptions, API credentials, private databases, or external tools.

## Checksums

Verify the archives from the repository root in Windows PowerShell:

```powershell
Get-FileHash .\platforms\claude\MIZAN-3.1.3-CLAUDE.zip -Algorithm SHA256
Get-FileHash .\platforms\gemini\MIZAN-3.1.3-GEMINI.zip -Algorithm SHA256
Get-FileHash .\platforms\openai\MIZAN-3.1.3-OPENAI.zip -Algorithm SHA256
```

Compare the resulting hashes with `SHA256SUMS-MIZAN-3.1.3-PLATFORMS.txt`. On Linux/macOS, run `sha256sum -c SHA256SUMS-MIZAN-3.1.3-PLATFORMS.txt`.
