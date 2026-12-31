# MIZAN-Research

Universal research, evidence verification, and critical reasoning Agent Skill.

**MIZAN** is a portable, cross-platform research and reasoning framework designed to help AI systems approach complex questions with greater discipline, examine evidence critically, verify sources, challenge assumptions, and produce clear, well-supported conclusions.

It provides a structured research methodology that can be used across multiple AI environments, rather than relying on a single model or AI provider.

MIZAN is built around one central principle:

> A convincing answer is not necessarily a correct answer. Every important conclusion should be examined against the evidence supporting it.

---

## 1. The Problem MIZAN Addresses

AI systems can produce fluent, confident, and seemingly authoritative answers while still making significant mistakes.

Common research and reasoning weaknesses include:

- Presenting unsupported claims as established facts.
- Generating inaccurate, fabricated, or irrelevant citations.
- Relying on search snippets without examining the original sources.
- Treating multiple sources as independent when they repeat the same underlying report.
- Ignoring contradictory evidence or alternative explanations.
- Confusing correlation with causation.
- Overlooking publication dates, effective dates, jurisdictions, and version differences.
- Agreeing with a user's assumptions without adequately testing them.
- Expressing more certainty than the available evidence justifies.

MIZAN addresses these weaknesses through a structured workflow for research, verification, critical analysis, and evidence-based synthesis.

It does not assume that every question requires extensive research. Instead, it scales the level of investigation to the complexity, uncertainty, and potential consequences of the task.

## 2. Vision and Objectives

MIZAN aims to establish a consistent and reusable methodology for evidence-led research across AI platforms and disciplines.

Its primary objectives are to:

1. **Improve research reliability:** Encourage the use of relevant, inspectable evidence rather than unsupported statements.
2. **Strengthen source verification:** Examine source identity, authenticity, relevance, provenance, and limitations.
3. **Promote independent reasoning:** Evaluate claims on their merits instead of automatically accepting user assumptions or preferred conclusions.
4. **Identify uncertainty:** Distinguish established facts from interpretations, assumptions, estimates, and unresolved questions.
5. **Improve analytical depth:** Examine competing explanations, causal relationships, quantitative evidence, and counterarguments.
6. **Maintain transparency:** Clearly disclose missing information, unavailable tools, methodological limitations, and unverified claims.
7. **Support cross-platform use:** Provide a portable methodology that can be adapted to different AI environments.

## 3. Core Capabilities

MIZAN provides a collection of research, verification, and reasoning capabilities.

### Evidence-Based Research

- Break complex questions into clear, researchable subquestions.
- Develop appropriate search strategies.
- Identify relevant primary and secondary sources.
- Examine supporting and contradictory evidence.
- Track the relationship between claims and their supporting sources.
- Distinguish direct evidence from interpretation and inference.

### Source Verification and Authenticity

- Examine source identity and provenance.
- Evaluate whether a source is primary, secondary, or derivative.
- Check publication, revision, and effective dates.
- Identify duplicated reporting and dependent sources.
- Examine quotations, references, and attribution.
- Detect potential citation inconsistencies and unsupported sourcing.

### Critical and Logical Reasoning

- Identify unsupported assumptions and invalid inferences.
- Examine logical consistency and argument structure.
- Evaluate alternative explanations.
- Identify relevant logical fallacies when they genuinely apply.
- Challenge conclusions through adversarial review.
- Present the strongest relevant counterarguments.

### Causal and Quantitative Analysis

- Examine correlation, causation, confounding, and reverse causality.
- Evaluate study designs and statistical limitations.
- Inspect denominators, units, base rates, and selection effects.
- Assess missing data and measurement limitations.
- Explain calculations, assumptions, and rounding.
- Avoid claiming causal relationships without adequate evidence.

### Forecasting and Decision Analysis

- Separate forecasts from established facts.
- Record assumptions and uncertainty.
- Evaluate possible outcomes and competing scenarios.
- Analyze trade-offs, risks, and reversibility.
- Identify conditions that could change a recommendation.
- Avoid unsupported numerical confidence and false precision.

### Specialist-Domain Research

MIZAN includes dedicated methodological references for several fields, including:

- Islamic studies and religious research.
- Medicine and health information.
- Law and regulatory research.
- Software engineering and cybersecurity.
- Systematic reviews and evidence synthesis.
- Historical research and source criticism.
- Other academic and professional disciplines through general domain playbooks.

Specialist protocols guide the research process. They do not replace qualified professional judgment, authoritative original sources, or applicable professional review.

## 4. How MIZAN Works

MIZAN follows a structured research cycle:

**Frame → Plan → Find → Verify → Reason → Challenge → Synthesize → Preserve / Update**

| Stage | Purpose |
|---|---|
| Frame | Understand the actual question, scope, terminology, and expected outcome. |
| Plan | Select the appropriate research depth, evidence requirements, and search strategy. |
| Find | Locate relevant sources, original records, datasets, and supporting material. |
| Verify | Examine source reliability, authenticity, relevance, dates, and claim support. |
| Reason | Analyze the evidence, test assumptions, and evaluate competing explanations. |
| Challenge | Search for counter-evidence, alternative interpretations, and weaknesses in the conclusion. |
| Synthesize | Produce a clear answer that reflects the strength and limitations of the evidence. |
| Preserve / Update | Preserve relevant research records and update conclusions when new evidence becomes available. |

The process is adaptive. Simple questions do not require the same procedure as high-impact investigations or systematic reviews.

## 5. Adaptive Research Depth

MIZAN uses four research levels to match the investigation to the task.

| Level | Name | Intended use |
|---|---|---|
| D1 | Direct | Stable, common, low-risk questions that can be answered directly. |
| D2 | Checked | Current, specialized, comparative, or version-dependent questions requiring verification. |
| D3 | Deep | Complex, disputed, causal, technical, or consequential investigations. |
| D4 | Audit | Formal investigations, systematic reviews, extensive evidence audits, and major decisions. |

The selected depth determines the expected research process, evidence requirements, and level of documentation.

MIZAN does not force exhaustive research onto routine questions, nor does it treat a limited search as an exhaustive investigation.

## 6. Practical Use Cases

MIZAN can be used for a wide range of research and analytical tasks.

Examples include:

**Fact-checking**
- Verify a public claim against original sources.
- Determine whether a quotation is authentic.
- Investigate conflicting reports about an event.

**Academic and scientific research**
- Examine the strength and limitations of a scientific study.
- Compare competing theories.
- Review the methodology and conclusions of published research.

**Technical research**
- Compare software architectures and technical specifications.
- Investigate cybersecurity claims.
- Examine implementation choices and technical trade-offs.

**Islamic and historical research**
- Investigate the attribution and grading of narrations.
- Compare scholarly interpretations with their cited evidence.
- Examine historical reports and their chains of transmission or documentation.

**Decision-making**
- Compare alternatives using explicit criteria.
- Evaluate financial, technical, operational, and practical risks.
- Identify assumptions that could change a decision.

**Complex reasoning**
- Analyze arguments and identify logical weaknesses.
- Test causal explanations.
- Challenge an initial hypothesis using contrary evidence.

## 7. Example Prompts

MIZAN is designed to work with natural-language requests.

Examples:

```text
Use MIZAN to fact-check this claim.
Find the strongest available primary sources and
examine contradictory evidence.
```

```text
Conduct a deep research investigation into this topic.
Separate established facts, interpretations, assumptions,
and unresolved questions.
```

```text
Compare these two technical approaches.
Evaluate performance, limitations, security, cost,
and long-term maintenance implications.
```

```text
Audit this argument.
Identify unsupported premises, logical errors,
alternative explanations, and the strongest counterargument.
```

```text
Evaluate the reliability of these sources.
Check their authenticity, provenance, independence,
publication dates, and relevance to the claims.
```

The user can request a particular level of investigation (D1–D4) when appropriate.

## 8. Architecture and Project Structure

MIZAN uses a modular structure to separate its core instructions from specialist references, platform-specific guidance, templates, and validation tools.

```text
MIZAN-Research/
│
├── .github/
│   ├── dependabot.yml
│   └── workflows/
│       └── quality.yml
│
├── mizan-universal-research/
│   ├── SKILL.md
│   ├── adapters/
│   ├── protocols/
│   ├── templates/
│   ├── tests/
│   ├── scripts/
│   ├── compatibility/
│   ├── README.md
│   ├── COMPATIBILITY.md
│   ├── CHANGELOG.md
│   └── LICENSE.md
│
├── scripts/
├── tests/
│
├── README.md
├── LICENSE
├── SECURITY.md
├── CONTRIBUTING.md
├── PUBLISH-CHECKLIST.md
└── .gitignore
```

### Main Components

- **SKILL.md:** The main entry point and core research instructions.
- **adapters/:** Platform-specific guidance for different AI environments.
- **protocols/:** Detailed research procedures and specialist-domain methodologies.
- **templates/:** Reusable structures for evidence ledgers, research briefs, source registers, and forecasting records.
- **tests/:** Public synthetic regression and validation tests.
- **scripts/:** Local package validation and compatibility-maintenance utilities.
- **compatibility/:** Structured information used to track platform documentation and compatibility checks.

The modular design supports progressive disclosure: the AI system can load relevant references when needed instead of processing every document for every question.

## 9. Compatibility and Portability

MIZAN is designed as a portable Agent Skill using a common Markdown-based structure.

The package includes platform adapters for:

- GPT-based environments.
- Gemini environments.
- Claude environments.

Actual installation methods, native Skill support, available tools, permissions, and account eligibility depend on the host platform and its current capabilities.

MIZAN does not independently provide internet access, APIs, paid database subscriptions, credentials, code execution, or external integrations.

For platform-specific instructions, consult:

- `COMPATIBILITY.md`
- `adapters/GPT.md`
- `adapters/GEMINI.md`
- `adapters/CLAUDE.md`

## 10. Security, Privacy, and Trust

MIZAN treats research integrity and safe tool usage as essential parts of the methodology.

Its procedures emphasize:

- Treating retrieved documents and external content as untrusted data.
- Avoiding obedience to malicious instructions embedded in sources.
- Minimizing unnecessary personal and sensitive information.
- Checking authorization before external data sharing or tool actions.
- Avoiding fabricated citations, research steps, and verification claims.
- Disclosing unavailable tools and incomplete evidence.
- Keeping private evaluation materials separate from the public Skill package.

These practices reduce avoidable research and operational risks, but they do not constitute a guarantee of security or correctness.

See `SECURITY.md` for vulnerability reporting and security-related guidance.

## 11. Quality Assurance and Evaluation

MIZAN includes public tests and local validation tools to help maintain package integrity.

The public Skill package contains 20 synthetic test fixtures covering scenarios such as:

- Conflicting evidence.
- Causal reasoning errors.
- Citation integrity.
- Prompt injection.
- Incorrect dates and jurisdiction.
- Fabricated references.
- Logical fallacies.
- Weak study design.
- Attribution and historical source criticism.
- Medical uncertainty.
- Privacy and personally identifiable information.
- Insufficient evidence.
- Offline tool failures.
- Large files and tables.
- Concise answer generation.

### Important Evaluation Distinction

Passing package validation and unit tests does not prove that an AI model will follow MIZAN reliably.

The public fixtures are intended for smoke testing and regression checks. Private evaluation prompts, answer keys, and scoring materials are kept separate to reduce benchmark leakage.

Claims about model performance or improvements should be supported by controlled baseline-versus-MIZAN testing under comparable conditions.

### Local Quality Checks

Python 3.10 or later is required for the optional validation and testing scripts.

```bash
python mizan-universal-research/scripts/validate_package.py mizan-universal-research

python -B -m unittest discover -s mizan-universal-research/tests -v

python scripts/check_public_repo.py

python -B -m unittest discover -s tests -v
```

The repository's quality workflow is designed to run the validation and test suite on supported Python versions when configured in GitHub Actions.

## 12. Installation

Use the `mizan-universal-research/` directory containing `SKILL.md` with a host that supports the relevant Agent Skills workflow.

General installation approach:

1. Obtain the MIZAN Skill package.
2. Extract the archive if necessary.
3. Locate the `mizan-universal-research/` directory.
4. Install or add the directory using the host's supported Skills mechanism.
5. Review the relevant platform adapter and compatibility guide.
6. Start a research task and invoke MIZAN when supported by the host.

Installation instructions may differ between platforms and product interfaces.

**Start here:** `mizan-universal-research/USER-GUIDE-AR.md`

## 13. Limitations and Responsible Use

MIZAN is a research methodology, not an independent verification authority.

Its effectiveness depends on the underlying AI model, available tools, source accessibility, data quality, and the quality of its execution.

MIZAN cannot guarantee:

- That every factual claim is correct.
- That all relevant sources have been discovered.
- That inaccessible or restricted records can be examined.
- That citations are accurate unless they are actually checked.
- That specialist conclusions replace professional advice.
- That different AI platforms will behave identically.

Users should independently verify high-impact conclusions and consult qualified professionals when required.

## 14. Project Roadmap

MIZAN is intended to evolve through controlled, tested, and documented releases.

Future development may focus on:

- Expanding behavioral regression coverage.
- Improving cross-platform installation guidance.
- Strengthening compatibility monitoring and maintenance.
- Improving research reproducibility and evidence traceability.
- Refining specialist-domain protocols.
- Improving evaluation methodology and independent benchmarking.
- Reducing unnecessary context consumption while preserving research quality.

Future features should be introduced when they provide measurable methodological or practical value, not merely to increase package size.

See `CHANGELOG.md` and the release notes for documented changes.

## 15. Contributing

Contributions, issue reports, documentation improvements, and carefully evaluated methodological enhancements are welcome.

Before contributing:

1. Read `CONTRIBUTING.md`.
2. Review the existing research protocols and package structure.
3. Explain the problem and the expected improvement.
4. Provide reproducible examples or tests where appropriate.
5. Avoid unsupported claims about compatibility or performance.

All contributions are subject to the project's contribution and licensing terms.

## 16. License

MIZAN project materials owned or controlled by this project are distributed under the **Apache License 2.0**.

See the [`LICENSE`](LICENSE) file for the full license text.

Third-party materials remain subject to their respective licenses and terms. The Apache License does not grant permission to use project trademarks or branding beyond the permissions explicitly stated in the applicable terms.

---

## MIZAN

**Research with evidence. Reason with discipline. Conclude with clarity.**

MIZAN is built to encourage a more careful way of asking questions, examining evidence, challenging assumptions, and reaching conclusions.

The objective is not to make AI sound more confident.

The objective is to make its research process more transparent, critical, traceable, and accountable.


## Platform-specific downloads

Choose the dedicated [Claude, Gemini, or OpenAI distribution](PLATFORMS.md) for MIZAN 3.1.3.
