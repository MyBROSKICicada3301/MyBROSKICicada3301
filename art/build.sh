#!/usr/bin/env bash
# Rebuild the banner from scratch. Needs Python 3.11+ with Pillow.
#   bash art/build.sh
set -euo pipefail
cd "$(dirname "$0")"
python3 generate_sheet.py
python3 wrap.py
