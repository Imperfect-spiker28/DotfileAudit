# DotfileAudit

Zero-dependency `.gitignore`, `.editorconfig`, and `.gitattributes` hygiene linter for CI/CD.

## Rules
- `DF001`: Checks `.gitignore` exists and ignores `.env` secrets, `.DS_Store`, and common build/cache directories.
- `DF002`: Flags duplicate ignore rules in `.gitignore`.
- `DF003`: Checks `.editorconfig` for `root = true`, `charset = utf-8`, and `end_of_line`.
- `DF004`: Checks `.gitattributes` for `* text=auto` line-ending normalization.

## Quick Start

```bash
pip install -e .
dotfileaudit check . --format text
dotfileaudit check . --strict --format json
```
