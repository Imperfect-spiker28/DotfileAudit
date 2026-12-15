#!/usr/bin/env bash
set -euo pipefail
echo 'Running DotfileAudit checks'
pytest -q
