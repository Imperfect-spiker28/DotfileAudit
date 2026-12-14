"""Core .gitignore, .editorconfig, and .gitattributes hygiene auditor."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path


@dataclass(frozen=True)
class Finding:
    rule_id: str
    severity: str
    file: str
    message: str


@dataclass
class Report:
    repo_root: str
    checked_files: list[str] = field(default_factory=list)
    findings: list[Finding] = field(default_factory=list)

    @property
    def passed(self) -> bool:
        return not any(f.severity == "error" for f in self.findings)


def _audit_gitignore(path: Path) -> list[Finding]:
    findings: list[Finding] = []
    if not path.is_file():
        return [Finding("DF001", "error", ".gitignore", "Missing .gitignore file at repository root.")]

    lines = [ln.strip() for ln in path.read_text(encoding="utf-8", errors="replace").splitlines()]
    rules = [ln for ln in lines if ln and not ln.startswith("#")]

    seen: set[str] = set()
    for rule in rules:
        if rule in seen:
            findings.append(Finding("DF002", "warning", ".gitignore", f"Duplicate ignore rule '{rule}'."))
        seen.add(rule)

    if not any(r == ".env" or r.startswith(".env.") or ".env*" in r for r in rules):
        findings.append(Finding("DF001", "error", ".gitignore", ".gitignore does not ignore .env secret files."))

    if not any(r in {".DS_Store", "*.DS_Store"} for r in rules):
        findings.append(Finding("DF001", "warning", ".gitignore", ".gitignore does not ignore macOS .DS_Store files."))

    if not any(r in {"__pycache__/", "node_modules/", "dist/", "build/", "*.pyc"} for r in rules):
        findings.append(
            Finding("DF001", "warning", ".gitignore", ".gitignore has no common build/cache directory ignore rule.")
        )

    return findings


def _audit_editorconfig(path: Path) -> list[Finding]:
    if not path.is_file():
        return [Finding("DF003", "warning", ".editorconfig", "Missing .editorconfig file.")]

    text = path.read_text(encoding="utf-8", errors="replace")
    findings: list[Finding] = []
    lowered = text.lower()
    if "root = true" not in lowered and "root=true" not in lowered:
        findings.append(Finding("DF003", "warning", ".editorconfig", ".editorconfig is missing 'root = true'."))
    if "charset = utf-8" not in lowered and "charset=utf-8" not in lowered:
        findings.append(Finding("DF003", "warning", ".editorconfig", ".editorconfig should declare 'charset = utf-8'."))
    if "end_of_line" not in lowered:
        findings.append(Finding("DF003", "warning", ".editorconfig", ".editorconfig should declare 'end_of_line'."))
    return findings


def _audit_gitattributes(path: Path) -> list[Finding]:
    if not path.is_file():
        return [Finding("DF004", "warning", ".gitattributes", "Missing .gitattributes file.")]

    lines = [ln.strip().lower() for ln in path.read_text(encoding="utf-8", errors="replace").splitlines()]
    active = [ln for ln in lines if ln and not ln.startswith("#")]
    findings: list[Finding] = []
    if not any("text=auto" in ln for ln in active):
        findings.append(
            Finding("DF004", "warning", ".gitattributes", ".gitattributes should include '* text=auto' normalization.")
        )
    return findings


def audit_dotfiles(repo_root: Path) -> Report:
    checked: list[str] = []
    findings: list[Finding] = []

    gi = repo_root / ".gitignore"
    ec = repo_root / ".editorconfig"
    ga = repo_root / ".gitattributes"

    for label, p in ((".gitignore", gi), (".editorconfig", ec), (".gitattributes", ga)):
        if p.is_file():
            checked.append(label)

    findings.extend(_audit_gitignore(gi))
    findings.extend(_audit_editorconfig(ec))
    findings.extend(_audit_gitattributes(ga))

    return Report(repo_root=str(repo_root), checked_files=checked, findings=findings)
