# Google Gemini Adapter

## Identify the host first

Distinguish Gemini Apps (web/mobile/Mac), Gemini CLI, and Google developer/API environments. Their Skill upload, file support, execution, grounding, and connected-app permissions are not interchangeable.

## Gemini Apps

- Skills are documented across Gemini web, mobile, and Mac app surfaces, subject to Google's current eligibility conditions.
- The documented local upload flow accepts a `SKILL.md`, folder, or ZIP with `SKILL.md` in its main skill folder. Confirm file-type and regional/account availability at the time of installation.
- Google currently states that scripts requiring internet access are not supported within Gemini Apps Skills and reference files must be uploaded with the Skill. MIZAN's compatibility-check script is a local maintainer utility, not a Gemini runtime dependency.
- Do not infer that a grounded summary means the original cited webpage was opened and inspected.

## Developer/API environments

Use the exact currently documented SDK/API, authentication, file, and tool mechanisms for that environment. Do not assume Gemini Apps Skills are automatically available in API agents or vice versa. API keys must come from secure environment configuration, never prompts or committed files.

## Execution rules

1. Check actual Search grounding/browser, file, code, extension, and Workspace access.
2. Distinguish grounding summaries from inspection of original source text.
3. Upload required Markdown references with the Skill where the host requires them.
4. For Workspace/Connected Apps, check user consent, scopes, and activity settings.
5. Preserve MIZAN's citation audit, privacy, and prompt-injection protections.
6. Never claim a script ran if the host blocks it or the capability is absent.

Official docs: https://support.google.com/gemini/answer/17094296
