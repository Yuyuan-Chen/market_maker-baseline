#!/usr/bin/env bash
set -euo pipefail

SUBMISSION_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PARENT_ROOT="$(cd "$SUBMISSION_ROOT/.." && pwd)"

if [ -f "$SUBMISSION_ROOT/v27_clean_repro/scripts/v27_07_full_raw_to_final.py" ]; then
  FULL_SCRIPT="$SUBMISSION_ROOT/v27_clean_repro/scripts/v27_07_full_raw_to_final.py"
elif [ -f "$PARENT_ROOT/v27_clean_repro/scripts/v27_07_full_raw_to_final.py" ]; then
  FULL_SCRIPT="$PARENT_ROOT/v27_clean_repro/scripts/v27_07_full_raw_to_final.py"
else
  echo "[ERROR] Cannot find v27_clean_repro/scripts/v27_07_full_raw_to_final.py"
  echo ""
  echo "To rerun full raw-to-final reproduction, provide the full research workspace:"
  echo "  v27_clean_repro/scripts/"
  echo "  v27_clean_repro/extracted_cells/"
  echo ""
  echo "The lightweight submission package only displays the reproduced result."
  echo "Run instead:"
  echo "  python scripts/run_all.py"
  exit 1
fi

echo "[FULL RAW-TO-FINAL RUNNER]"
echo "FULL_SCRIPT=$FULL_SCRIPT"
echo ""

python "$FULL_SCRIPT" --overwrite --validate-cands "$@"
