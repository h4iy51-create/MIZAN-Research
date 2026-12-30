# GPT / ChatGPT / Codex Adapter

## Identify the host first

Distinguish ChatGPT web/mobile/desktop, a custom GPT, Codex CLI/IDE, and an API-built agent. A GPT model does not itself install a Skill. Check whether the exact surface supports native Skills, project instructions, file tools, web search, code execution, and connectors.

## Installation map

- Standalone Skills are documented for ChatGPT desktop, Codex CLI, and the IDE extension. Skills distributed inside plugins can be available across ChatGPT web, desktop, and mobile. These are distinct delivery paths; do not promise standalone upload in every ChatGPT surface.
- Codex user scope: `$HOME/.agents/skills/`; repo scope: `.agents/skills/` (including supported parent/root scopes); admin scope may be `/etc/codex/skills/`. Follow the installed version's documentation.
- If native Skills are unavailable, use SKILL.md and only the relevant references as project instructions or context. Label this a manual fallback, not installation.
- API integrations require an application-managed sandbox or file/tool configuration; a ZIP upload does not itself give an API agent tools.

## Execution rules

1. Inspect current tools and permissions before claiming web, file, code, browser, or connector access.
2. For user files, use the host's file search/read mechanism first.
3. Cite using the host's native citation/file-citation format. A URL or citation label is not proof of source support.
4. Inspect connector scopes and side effects before use; minimize outbound data.
5. Load only the domain protocol(s) and reference files needed for the task.
6. For current facts, inspect original sources, not only search snippets or generated summaries.
7. No external web call, shell command, or local file operation should be claimed unless actually executed.

## Limits

The adapter does not install connectors, create credentials, grant network access, or make a web-only ChatGPT surface support standalone Skills. Keep all core research, citation, privacy, and safety requirements from SKILL.md unchanged.

Official docs: https://learn.chatgpt.com/docs/build-skills | https://help.openai.com/en/articles/20001066-skills-in-chatgpt | https://developers.openai.com/api/docs/guides/tools-skills
