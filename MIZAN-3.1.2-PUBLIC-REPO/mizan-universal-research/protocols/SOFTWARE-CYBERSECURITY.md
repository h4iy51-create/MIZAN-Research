# Software Engineering and Cybersecurity Research Protocol

Use for software behavior, code review, system design, dependencies, vulnerabilities, benchmarks, and security analysis. Distinguish static reasoning from executed tests and authorized security testing.

## 1. Pin the environment

Record product/project, edition, exact version/build, release date, operating system, architecture, runtime/compiler, dependencies, configuration, feature flags, and documentation revision. “Latest” must be checked against official release channels at the time of research.

## 2. Source hierarchy

Prefer official docs, standards, source code/repositories, release notes, changelogs, package registries, advisories, CVE records, maintainer issue trackers, reproducible tests, and independent technical research. Forums and blogs are useful leads, not definitive behavior. Check commit/tag/version and distinguish stable from preview/beta features.

## 3. Code correctness and quality

Review requirements, inputs/outputs, invariants, error handling, concurrency, state, performance, maintainability, compatibility, accessibility, and test coverage. Look for boundary cases, null/empty values, encoding, timezone, overflow, precision, race conditions, resource exhaustion, and backward compatibility. Do not confuse compilation with correctness or security.

When execution is available and authorized, run focused tests in a controlled environment. Record exact command, version, environment, result, and limitations. Do not claim execution if only static review occurred.

## 4. Security threat modeling

Identify assets, trust boundaries, actors, attack surfaces, privilege boundaries, data flows, attacker capabilities, and impact. Map findings to a recognized taxonomy (for example, CWE/OWASP) only when the classification fits. Verify affected versions, preconditions, reachability, exploitability, and mitigations using authoritative advisories and reproducible evidence.

## 5. Authorized testing only

Do not scan, exploit, access, or modify systems without clear authorization and scope. Keep proof-of-concept work in a local lab or explicitly authorized environment. Prefer defensive explanation, detection, patching, secure configuration, and safe reproduction. Do not provide operational details that would enable harmful misuse contrary to applicable safety rules.

## 6. Dependencies and supply chain

Check package identity, namespace/typosquatting, maintainer, repository, release provenance, signatures/checksums, transitive dependencies, known vulnerabilities, licenses, and maintenance status. A matching name alone does not establish authenticity. Avoid installing untrusted packages during review.

## 7. Benchmarks and comparisons

Normalize hardware, OS, software build, settings, workload, dataset, warm-up, repetition, sampling, and measurement tool. Distinguish synthetic benchmark from user workload; report variance and bottlenecks. Do not infer general performance from a single test.

## 8. Reporting

Classify each finding by severity, confidence, affected version, preconditions, evidence, impact, and remediation. Mark unverified vulnerabilities as hypotheses. Include reproducible steps only when safe and authorized. State what was not tested.
