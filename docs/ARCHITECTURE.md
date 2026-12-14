# DotfileAudit Architecture

## Source Modules

- `src/dotfileaudit/__init__.py`
- `src/dotfileaudit/auditor.py`
- `src/dotfileaudit/cli.py`

## Design Principles
- Zero external runtime dependencies (Python standard library only where applicable).
- Deterministic exit codes (`0` pass, non-zero fail) for CI/CD integration.
- Machine-readable JSON output alongside human-readable terminal summaries.
