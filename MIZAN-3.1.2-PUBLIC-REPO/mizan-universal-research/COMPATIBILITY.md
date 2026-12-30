# Platform Compatibility — MIZAN 3.1.2

**Last manual documentation review:** 2026-12-30. Recheck before installation because host capabilities and account availability change.

## Three separate compatibility levels

- **Structural:** the package follows the portable Agent Skills directory convention with `SKILL.md` and supporting Markdown files.
- **Operational:** the host can install/load the skill and expose its references, scripts, search, file, code, or connector tools.
- **Behavioral:** the model actually follows MIZAN's method on controlled tasks. This requires live evaluation; structural compliance does not prove behavior.

## Surface matrix

| Surface | Structural support | Operational caveats |
|---|---|---|
| Gemini Apps web/mobile/Mac | Agent Skills-style `SKILL.md` and supporting files are documented | Skills availability and file upload differ by surface; local upload flow is documented in Gemini Apps. Internet-dependent scripts are not supported within Gemini Apps Skills; upload references with the Skill. |
| Claude.ai | Skill folder with `SKILL.md`; custom ZIP upload documented | Skills and code execution/file creation must be enabled; organization policy and current account UI control availability. |
| Claude Code | Filesystem Skill directories documented | Personal `~/.claude/skills/`; project `.claude/skills/`. Network and permissions depend on local configuration. |
| Claude API | Skill bundles and API upload documented | Separate API upload/tool configuration; do not assume sync with claude.ai or Claude Code. Verify container capabilities. |
| ChatGPT desktop | Standalone Skills documented | Depends on current product availability and workspace/account settings. |
| Codex CLI / IDE | Filesystem Skills documented | User/repository/admin discovery locations are version-sensitive; follow current Codex docs. |
| ChatGPT web/mobile | Skills packaged in plugins can be distributed across supported ChatGPT surfaces | Do not equate plugin distribution with standalone Skills upload. |
| OpenAI API | API Skills and sandbox integration documented | Requires API application configuration and tools; does not inherently provide web search or third-party access. |

## MIZAN-specific compatibility limits

1. The adapter files are guidance, not executable connectors or installed tools.
2. The Skill's optional local scripts are maintainer utilities. They are not required for research and may be unavailable in hosted Skills environments.
3. `check_compatibility.py` uses network only when a maintainer explicitly runs it locally with `--check`; it detects HTTP/content changes, not semantic policy changes.
4. `eval_runner.py` in the separate evaluator uses direct model APIs and provides **text-only API tests** unless a platform-specific tool-enabled harness is separately configured. It does not prove native Skill activation or browser/tool behavior.
5. Do not infer account eligibility from model name, subscription label, or another surface's support. Check the actual UI and official documentation.

## Official documentation sources

- Agent Skills specification: https://agentskills.io/specification
- Gemini Apps Skills: https://support.google.com/gemini/answer/17094296
- Claude Skills Help: https://support.claude.com/en/articles/12512180-use-skills-in-claude
- Claude Platform Skills: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- ChatGPT/Codex Skills: https://learn.chatgpt.com/docs/build-skills
- OpenAI API Skills: https://developers.openai.com/api/docs/guides/tools-skills

## Update procedure

Run `python scripts/check_compatibility.py --check`. Review each changed/failed official page manually. Only after human review update this file's date and claims, then run the package validator to regenerate SHA-256 manifests. Never automatically rewrite compatibility claims based only on a page hash.
