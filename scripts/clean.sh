#!/usr/bin/env bash
set -euo pipefail

find . -type d \( -name "__pycache__" -o -name ".pytest_cache" -o -name "*.egg-info" \) -prune -exec rm -rf {} +
find . -type f \( -name "*.pyc" -o -name ".coverage" -o -name "coverage.xml" \) -delete

