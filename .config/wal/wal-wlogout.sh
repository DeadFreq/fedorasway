#!/usr/bin/env bash
# wal-wlogout.sh: Sync wlogout icons and theme with pywal

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
python3 "$SCRIPT_DIR/wal-wlogout.py"
