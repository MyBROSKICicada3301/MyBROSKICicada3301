#!/usr/bin/env bash
# Rebuild every banner and section strip. Needs Python 3.11+ with Pillow.
#   bash art/build.sh
set -euo pipefail
cd "$(dirname "$0")"
python3 wrap.py
