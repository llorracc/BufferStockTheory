#!/usr/bin/env bash
# Build the paper's web edition: BufferStockTheory.md and mystmd-math-macros.yml from the LaTeX
# (tex2myst.py; no pandoc), then check them and build the site with mystmd (validate.py).
#
#   bash tools/build-myst/build.sh        (or: make myst)
#
# Python: $BST_MYST_PYTHON if set, else /usr/bin/python3, else python3; it needs PyYAML.
set -euo pipefail

REPO_ROOT="$(git rev-parse --show-toplevel)"
cd "$REPO_ROOT"
PIPELINE_DIR="tools/build-myst"
BUILD_DIR="_build/myst"
mkdir -p "$BUILD_DIR"

choose_py() {
  local candidates=()
  if [ -n "${BST_MYST_PYTHON:-}" ]; then
    candidates+=("$BST_MYST_PYTHON")
  fi
  candidates+=("/usr/bin/python3" "python3")
  for c in "${candidates[@]}"; do
    if "$c" -c "import yaml" >/dev/null 2>&1; then
      echo "$c"
      return 0
    fi
  done
  echo "ERROR: no python3 with PyYAML found. Tried: ${candidates[*]}" >&2
  echo "  Install PyYAML, or set BST_MYST_PYTHON to a python with it." >&2
  exit 1
}
PY="$(choose_py)"
echo "  python: $PY"

echo "─── tex2myst.py: the LaTeX to MyST ───"
"$PY" "$PIPELINE_DIR/tex2myst.py" --flat "$BUILD_DIR/flat.tex"
echo "─── validate.py: checks, and the site build ───"
"$PY" "$PIPELINE_DIR/validate.py"
echo
echo "✔ BufferStockTheory.md written ($(wc -l < BufferStockTheory.md) lines)"
