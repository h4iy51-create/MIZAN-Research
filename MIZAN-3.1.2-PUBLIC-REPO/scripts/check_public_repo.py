#!/usr/bin/env python3
"""Offline checks for the public MIZAN repository boundary and CI hardening."""
from __future__ import annotations
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "README.md", "LICENSE", "SECURITY.md", "CONTRIBUTING.md",
    "PUBLISH-CHECKLIST.md", ".gitignore",
    ".github/workflows/quality.yml", ".github/dependabot.yml",
    "scripts/check_public_repo.py", "mizan-universal-research/SKILL.md",
]
FORBIDDEN_NAMES = {"ANSWER-KEY.md", "eval_runner.py", "MIZAN-EVALUATOR.zip", "MIZAN-3.1.0-COMPLETE.zip"}

def validate(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    for rel in REQUIRED:
        if not (root / rel).is_file():
            errors.append(f"missing required public-repository file: {rel}")
    for path in root.rglob("*"):
        if path.is_symlink():
            errors.append(f"symlink is not allowed in release tree: {path.relative_to(root)}")
        if path.is_file() and (path.name in FORBIDDEN_NAMES or "MIZAN-EVALUATOR" in path.parts):
            errors.append(f"private evaluator material found in public tree: {path.relative_to(root)}")
        lower_name = path.name.lower()
        if path.is_file() and (
            lower_name in {".env", "id_rsa", "id_ed25519"}
            or (lower_name.startswith(".env.") and lower_name != ".env.example")
        ):
            errors.append(f"sensitive local file found in public tree: {path.relative_to(root)}")
    workflow = root / ".github/workflows/quality.yml"
    if workflow.is_file():
        text = workflow.read_text(encoding="utf-8")
        if not re.search(r"(?m)^permissions:\s*\n\s+contents:\s+read\s*$", text):
            errors.append("workflow must declare contents: read permissions")
        if re.search(r"(?m)^\s*-\s*uses:\s*[^\s]+@(?![0-9a-f]{40}\b)", text):
            errors.append("every GitHub Action must be pinned to a full 40-character commit SHA")
        if re.search(r"(?m)^\s*permissions:\s*write-all\s*$", text):
            errors.append("workflow must not request write-all permissions")
    license_text = (root / "LICENSE").read_text(encoding="utf-8") if (root / "LICENSE").is_file() else ""
    required_license_markers = [
        "Apache License", "Version 2.0, January 2004",
        "1. Definitions.", "2. Grant of Copyright License.",
        "3. Grant of Patent License.", "4. Redistribution.",
        "5. Submission of Contributions.", "6. Trademarks.",
        "7. Disclaimer of Warranty.", "8. Limitation of Liability.",
        "9. Accepting Warranty or Additional Liability.",
        "END OF TERMS AND CONDITIONS",
    ]
    if any(marker not in license_text for marker in required_license_markers):
        errors.append("LICENSE must contain the complete canonical Apache License, Version 2.0 text")
    skill_text = (root / "mizan-universal-research/SKILL.md").read_text(encoding="utf-8") if (root / "mizan-universal-research/SKILL.md").is_file() else ""
    if not re.search(r"(?m)^license:\s*Apache-2\.0\s*$", skill_text):
        errors.append("Skill frontmatter must declare license: Apache-2.0")
    skill_license = (root / "mizan-universal-research/LICENSE.md").read_text(encoding="utf-8") if (root / "mizan-universal-research/LICENSE.md").is_file() else ""
    if "SPDX identifier: `Apache-2.0`" not in skill_license:
        errors.append("Skill LICENSE.md must declare SPDX identifier Apache-2.0")
    return errors

def main() -> int:
    errors = validate()
    if errors:
        for error in errors:
            print("FAIL:", error)
        print(f"Public repository check: {len(errors)} error(s)")
        return 1
    print("Public repository check: PASS (required files, private-evaluator exclusion, and CI guardrails)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
