"""CLI entrypoint for DotfileAudit."""

from __future__ import annotations

import argparse
from dataclasses import asdict
import json
from pathlib import Path

from .auditor import audit_dotfiles


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="dotfileaudit",
        description="Audit .gitignore, .editorconfig, and .gitattributes hygiene.",
    )
    sub = parser.add_subparsers(dest="command", required=True)
    check_p = sub.add_parser("check", help="Audit repository dotfiles.")
    check_p.add_argument("repo_root", nargs="?", default=".", help="Repository root directory.")
    check_p.add_argument("--strict", action="store_true", help="Fail on warnings.")
    check_p.add_argument("--format", choices=("text", "json"), default="text", help="Output format.")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    report = audit_dotfiles(Path(args.repo_root).resolve())
    has_warnings = any(f.severity == "warning" for f in report.findings)
    passed = report.passed and (not args.strict or not has_warnings)

    if args.format == "json":
        payload = {
            "repo_root": report.repo_root,
            "checked_files": report.checked_files,
            "findings": [asdict(f) for f in report.findings],
            "passed": passed,
        }
        print(json.dumps(payload, indent=2))
    else:
        print(f"Dotfiles checked in {report.repo_root}: {', '.join(report.checked_files) or 'none'}")
        for f in report.findings:
            print(f"[{f.severity.upper()}] {f.rule_id} ({f.file}): {f.message}")
        print(f"Result: {'PASS' if passed else 'FAIL'}")

    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
