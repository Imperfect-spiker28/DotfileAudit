#!/usr/bin/env bash
echo '### DotfileAudit Verification' >> "$GITHUB_STEP_SUMMARY"
pytest -q >> "$GITHUB_STEP_SUMMARY"
