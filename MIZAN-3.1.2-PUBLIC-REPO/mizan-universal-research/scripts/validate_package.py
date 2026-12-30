#!/usr/bin/env python3
"""Validate a MIZAN Skill tree and optional release ZIP. No network or subprocess access."""
from __future__ import annotations
import argparse, hashlib, json, re, stat, sys, zipfile
from pathlib import Path, PurePosixPath

MAX_FILE_BYTES = 20 * 1024 * 1024
MAX_TOTAL_BYTES = 100 * 1024 * 1024
MAX_ZIP_RATIO = 500
REQUIRED = [
    "README.md", "COMPATIBILITY.md", "CHANGELOG.md", "LICENSE.md", "USER-GUIDE-AR.md", "AUDIT-REPORT-AR.md", "VALIDATION-REPORT.md", "TEST-RESULTS.md",
    "EVALUATION.md", "BENCHMARK-PROTOCOL.md", "MIZAN_VERSION",
    "adapters/GPT.md", "adapters/GEMINI.md", "adapters/CLAUDE.md",
    "protocols/DOMAIN-PLAYBOOKS.md", "protocols/ISLAMIC-STUDIES.md", "protocols/MEDICINE-HEALTH.md",
    "protocols/LAW-REGULATION.md", "protocols/SOFTWARE-CYBERSECURITY.md",
    "protocols/CONTEXT-AND-LARGE-FILES.md", "protocols/SECURITY-AND-PRIVACY.md", "protocols/OFFLINE-AND-TOOL-FAILURE.md",
    "protocols/CAUSAL-INFERENCE.md", "protocols/SYSTEMATIC-REVIEW.md", "protocols/SOURCE-AUTHENTICITY.md",
    "protocols/CONFLICT-RESOLUTION.md", "protocols/FORECASTING.md", "protocols/DECISION-ANALYSIS.md", "protocols/RESEARCH-ETHICS.md",
    "templates/EVIDENCE-LEDGER.md", "templates/RESEARCH-BRIEF.md", "templates/SOURCE-REGISTER.md", "templates/FORECAST-LOG.md",
    "scripts/validate_package.py", "scripts/check_compatibility.py", "compatibility/sources.json", "compatibility/state.json",
]

class Result:
    def __init__(self): self.checks=[]; self.warnings=[]; self.errors=[]
    def ok(self,s): self.checks.append(s)
    def warn(self,s): self.warnings.append(s)
    def err(self,s): self.errors.append(s)

def safe_relpath(raw: str) -> PurePosixPath:
    if not raw or "\\" in raw or "\x00" in raw:
        raise ValueError("empty, backslash, or NUL path")
    p = PurePosixPath(raw)
    if p.is_absolute() or any(part in ("", ".", "..") for part in p.parts):
        raise ValueError("absolute or traversal path")
    if p.parts and ":" in p.parts[0]:
        raise ValueError("drive-qualified path")
    return p

def sha256_file(path: Path) -> str:
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024), b""): h.update(chunk)
    return h.hexdigest()

def read_package_version(root: Path) -> str:
    """Read and validate the package's canonical MAJOR.MINOR.PATCH version."""
    path = root / "MIZAN_VERSION"
    if not path.is_file():
        raise ValueError("missing MIZAN_VERSION")
    version = path.read_text(encoding="utf-8").strip()
    if not re.fullmatch(r"(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)", version):
        raise ValueError(f"invalid semantic version in MIZAN_VERSION: {version!r}")
    return version

def parse_frontmatter(text: str):
    if not text.startswith("---\n"): raise ValueError("missing YAML frontmatter")
    end=text.find("\n---\n",4)
    if end<0: raise ValueError("unterminated YAML frontmatter")
    block=text[4:end]
    name=re.search(r"(?m)^name:\s*([a-z0-9-]+)\s*$",block)
    desc=re.search(r"(?m)^description:\s*(.+)$",block)
    return (name.group(1) if name else None, desc.group(1).strip().strip('"') if desc else None, block)

def validate_tree(root: Path) -> Result:
    r=Result()
    if root.is_symlink(): r.err('Skill root may not be a symlink'); return r
    root=root.resolve()
    if not root.is_dir(): r.err(f"Skill root is not a directory: {root}"); return r
    skill_path=root/'SKILL.md'
    if not skill_path.is_file(): r.err("Missing root SKILL.md"); skill=""
    else:
        try: skill=skill_path.read_text(encoding='utf-8'); r.ok("Root SKILL.md exists and is valid UTF-8")
        except UnicodeDecodeError: skill=""; r.err("SKILL.md is not valid UTF-8")
    if skill:
        try:
            name,desc,block=parse_frontmatter(skill)
            if not name or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*",name) or len(name)>64: r.err("Invalid Skill name in frontmatter")
            elif name != root.name: r.err(f"Skill directory '{root.name}' does not match frontmatter name '{name}'")
            else: r.ok("Skill name valid and matches directory")
            if not desc or len(desc)>1024 or '<' in desc or '>' in desc: r.err("Skill description is missing or invalid")
            else: r.ok("Skill description satisfies metadata constraints")
            try:
                version = read_package_version(root)
                metadata_version = re.search(r'(?m)^\s*version:\s*["\']([^"\']+)["\']\s*$', block)
                title_matches = re.search(rf"(?m)^# MIZAN {re.escape(version)} — Research & Reasoning$", skill)
                readme = (root / "README.md").read_text(encoding="utf-8") if (root / "README.md").is_file() else ""
                readme_matches = readme.startswith(f"# MIZAN Universal Research — {version}\n")
                if not metadata_version or metadata_version.group(1) != version:
                    r.err("SKILL.md metadata version does not match MIZAN_VERSION")
                elif not title_matches:
                    r.err("SKILL.md title version does not match MIZAN_VERSION")
                elif not readme_matches:
                    r.err("README.md version does not match MIZAN_VERSION")
                else:
                    r.ok(f"Version metadata, title, README, and MIZAN_VERSION agree: {version}")
            except (OSError, UnicodeDecodeError, ValueError) as e:
                r.err(f"Cannot validate canonical package version: {e}")
            line_count=len(skill.splitlines())
            if line_count<=500: r.ok(f"SKILL.md line count {line_count} <= 500")
            else: r.err(f"SKILL.md exceeds 500 lines ({line_count})")
        except ValueError as e: r.err(str(e))
    for rel in REQUIRED:
        p=root/rel
        if p.is_file(): r.ok(f"Required file exists: {rel}")
        else: r.err(f"Missing required file: {rel}")
    # One and only one SKILL.md in the install tree.
    skill_files=list(root.rglob('SKILL.md'))
    if len(skill_files)==1: r.ok("Exactly one canonical SKILL.md exists")
    else: r.err(f"Expected one canonical SKILL.md; found {len(skill_files)}")
    # Walk files without following symlinks.
    total=0
    for p in root.rglob('*'):
        if '__pycache__' in p.parts or p.suffix.lower() in {'.pyc','.pyo'}:
            r.err(f"Generated bytecode/cache must not ship: {p.relative_to(root)}"); continue
        if p.is_symlink(): r.err(f"Symlink forbidden in portable Skill package: {p.relative_to(root)}"); continue
        if not p.is_file(): continue
        rel=p.relative_to(root).as_posix()
        try: safe_relpath(rel)
        except ValueError as e: r.err(f"Unsafe package path {rel}: {e}"); continue
        size=p.stat().st_size; total+=size
        if size>MAX_FILE_BYTES: r.err(f"File too large: {rel} ({size} bytes)")
        if p.suffix.lower() in {'.zip','.7z','.rar'}: r.err(f"Nested archive forbidden: {rel}")
        try: p.read_text(encoding='utf-8')
        except UnicodeDecodeError: r.err(f"Non-UTF-8 text file: {rel}")
        if any(x in p.name for x in ('╪','┘','�')): r.err(f"Mojibake filename: {rel}")
        if 'ANSWER-KEY' in p.name.upper(): r.err(f"Evaluator leakage: {rel}")
    if total<=MAX_TOTAL_BYTES: r.ok(f"Total package size within limit ({total} bytes)")
    else: r.err(f"Package exceeds total size limit ({total} bytes)")
    # Check markdown links and code-form path references.
    for doc in root.rglob('*.md'):
        try: content=doc.read_text(encoding='utf-8')
        except UnicodeDecodeError: continue
        for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)",content):
            target=target.strip().split()[0] if target.strip() else ''
            if not target or target.startswith(('https://','http://','mailto:','#')): continue
            raw=target.split('#',1)[0].split('?',1)[0]
            if not raw: continue
            try:
                rel=safe_relpath(str((PurePosixPath(doc.relative_to(root).parent)/raw)))
            except ValueError:
                r.err(f"Unsafe Markdown link in {doc.relative_to(root)}: {target}"); continue
            dst=(root/Path(*rel.parts)).resolve()
            try: dst.relative_to(root)
            except ValueError: r.err(f"Markdown link escapes package: {target}"); continue
            if dst.exists(): r.ok(f"Markdown link exists: {doc.relative_to(root)} -> {target}")
            else: r.err(f"Broken Markdown link: {doc.relative_to(root)} -> {target}")
    # Required fixture count/schema and no duplicated fixture basenames.
    fixtures=sorted((root/'tests'/'fixtures').glob('*.json')) if (root/'tests'/'fixtures').is_dir() else []
    if len(fixtures)==20: r.ok("Exactly 20 behavioral fixture JSON files")
    else: r.err(f"Expected 20 JSON fixtures; found {len(fixtures)}")
    for f in fixtures:
        try:
            data=json.loads(f.read_text(encoding='utf-8'))
            for k in ('id','title','category','prompt','references'):
                if k not in data: raise ValueError(f"missing {k}")
            if not isinstance(data['prompt'],str) or not data['prompt'].strip(): raise ValueError("empty prompt")
            if not isinstance(data['references'],list): raise ValueError("references must be a list")
            if any(k in data for k in ('expected_behaviors','hard_failures','answer','expected_answer','rubric')): raise ValueError("fixture leaks evaluator-only scoring content")
            for ref in data['references']:
                rel=safe_relpath(ref); target=(root/Path(*rel.parts)).resolve(); target.relative_to(root)
                if not target.is_file(): raise ValueError(f"missing reference {ref}")
            r.ok(f"Fixture schema valid: {f.name}")
        except Exception as e: r.err(f"Invalid fixture {f.name}: {e}")
    # Check rubric counts
    ev=root/'EVALUATION.md'
    if ev.exists():
        txt=ev.read_text(encoding='utf-8')
        count=len(re.findall(r"(?m)^### \d{2} — ",txt))
        if count==20: r.ok("Evaluation lists 20 scenarios")
        else: r.err(f"Evaluation lists {count} scenarios; expected 20")
        if re.search(r"Maximum: 28 points", txt): r.ok("Evaluation score maximum is 28")
        else: r.err("Evaluation maximum not set to 28")
        dims=len(re.findall(r"(?m)^\| [A-Z][^|]+ \|", txt.split("## Scoring rubric",1)[1].split("## Hard failures",1)[0]))-1
        if dims==14: r.ok("Evaluation rubric has 14 scored dimensions")
        else: r.err(f"Expected 14 rubric dimensions; found {dims}")
    # Hash manifest coverage and security-safe parsing.
    mf=root/'SHA256SUMS.txt'
    if not mf.is_file(): r.err("Missing SHA256SUMS.txt")
    else:
        entries={}
        for line in mf.read_text(encoding='utf-8').splitlines():
            m=re.fullmatch(r"([0-9a-f]{64})  (.+)",line)
            if not m: r.err(f"Malformed manifest line: {line[:100]}"); continue
            digest,raw=m.groups()
            try: rel=safe_relpath(raw)
            except ValueError as e: r.err(f"Unsafe manifest path {raw}: {e}"); continue
            if raw in entries: r.err(f"Duplicate manifest path: {raw}"); continue
            entries[raw]=digest; p=root/Path(*rel.parts)
            if p.is_symlink() or not p.is_file() or sha256_file(p)!=digest: r.err(f"Manifest mismatch: {raw}")
        expected={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p.name!='SHA256SUMS.txt' and not p.is_symlink()}
        if set(entries)==expected: r.ok("SHA256 manifest exactly covers all non-manifest files")
        else: r.err(f"Manifest coverage mismatch: missing={sorted(expected-set(entries))}, extra={sorted(set(entries)-expected)}")
    return r

def validate_archive(archive: Path, root: Path) -> Result:
    r=Result(); root=root.resolve()
    if archive.is_symlink(): r.err('Archive path may not be a symlink'); return r
    archive=archive.resolve()
    try:
        with zipfile.ZipFile(archive) as z:
            infos=z.infolist(); names=[i.filename for i in infos]
            if len(names)!=len(set(names)): r.err("ZIP has duplicate member names")
            else: r.ok("ZIP member names are unique")
            total=0
            preflight_ok=True
            for i in infos:
                try: safe_relpath(i.filename.rstrip('/'))
                except ValueError as e: r.err(f"Unsafe ZIP member {i.filename}: {e}"); preflight_ok=False; continue
                if i.file_size>MAX_FILE_BYTES: r.err(f"ZIP member exceeds per-file limit: {i.filename}"); preflight_ok=False
                total+=i.file_size
                if i.compress_size and i.file_size/i.compress_size>MAX_ZIP_RATIO: r.err(f"Suspicious compression ratio: {i.filename}"); preflight_ok=False
                mode=(i.external_attr >> 16) & 0xFFFF
                if stat.S_ISLNK(mode): r.err(f"ZIP symlink forbidden: {i.filename}"); preflight_ok=False
            if total>MAX_TOTAL_BYTES: r.err("ZIP exceeds total uncompressed size limit"); preflight_ok=False
            else: r.ok("ZIP uncompressed size within limit")
            # Only decompress/CRC-test after path, size, and symlink preflight succeeds.
            if preflight_ok:
                bad=z.testzip()
                if bad: r.err(f"ZIP CRC failure: {bad}")
                else: r.ok("ZIP CRC test passed")
            prefix=root.name+'/'
            if all(n.startswith(prefix) for n in names): r.ok("ZIP has one canonical top-level Skill directory")
            else: r.err("ZIP members do not share the canonical Skill root")
            actual={n for n in names if not n.endswith('/')}
            expected={prefix+p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
            if actual==expected: r.ok("ZIP file set exactly matches Skill tree")
            else: r.err(f"ZIP membership mismatch: missing={sorted(expected-actual)}, extra={sorted(actual-expected)}")
            if actual==expected and preflight_ok:
                for n in sorted(actual):
                    rel=n[len(prefix):]
                    if hashlib.sha256(z.read(n)).hexdigest()!=sha256_file(root/rel):
                        r.err(f"ZIP content differs from tree: {rel}")
                if not r.errors: r.ok("ZIP file contents byte-match the validated Skill tree")
    except (OSError,zipfile.BadZipFile) as e: r.err(f"Cannot validate ZIP: {type(e).__name__}: {e}")
    return r

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('skill_dir',type=Path,nargs='?',default=Path(__file__).resolve().parents[1])
    ap.add_argument('--archive',type=Path)
    args=ap.parse_args()
    res=validate_tree(args.skill_dir)
    if args.archive:
        ar=validate_archive(args.archive,args.skill_dir)
        res.checks.extend(ar.checks); res.warnings.extend(ar.warnings); res.errors.extend(ar.errors)
    print(f"MIZAN validation: {len(res.checks)} checks, {len(res.warnings)} warnings, {len(res.errors)} errors")
    for x in res.checks: print('PASS:',x)
    for x in res.warnings: print('WARN:',x)
    for x in res.errors: print('FAIL:',x)
    return 1 if res.errors else 0
if __name__=='__main__': raise SystemExit(main())
