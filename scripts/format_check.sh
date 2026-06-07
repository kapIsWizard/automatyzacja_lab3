#!/usr/bin/env bash
set -euo pipefail

PYTHON_BIN=".venv/bin/python"

if [[ ! -x "${PYTHON_BIN}" ]]; then
  PYTHON_BIN="${PYTHON:-python3}"
fi

"${PYTHON_BIN}" -m black --check text_tool tests

