#!/bin/bash
# Reproduce the paper's computed results, in the Python environment that uv.lock pins
# (reproduce/reproduce_environment_comp_uv.sh builds it, or brings it up to date, first).
#
#   ./reproduce/computed.sh [MIN|MAX]
#     MIN, the default: the figures the main notebook draws, and HARK's test of Harmenberg's method
#     MAX: also every other notebook in Code/Python, among them ApndxBalancedGrowthcNrmAndCov.ipynb.
#          They need a lot of memory and take many hours (you might run them overnight).

mode="${1:-MIN}"
if [[ $# -gt 1 || ( "$mode" != MIN && "$mode" != MAX ) ]]; then
    echo "Usage: $0 [MIN|MAX]" >&2
    echo "  MIN, the default: the main notebook's figures and the test of Harmenberg's method" >&2
    echo "  MAX: also every other notebook in Code/Python (a lot of memory, many hours)" >&2
    exit 1
fi

cd "$(dirname "$0")/.." || exit 1 # the repository's root
# shellcheck source=reproduce/reproduce_environment_comp_uv.sh
source reproduce/reproduce_environment_comp_uv.sh || exit 1

failed=()
cd Code/Python || exit 1

echo '' ; echo 'Producing figures' ; echo ''
main=BufferStockTheory-Problems-and-Solutions-Source
jupyter nbconvert --to script "$main.ipynb" && ipython "$main.py" || failed+=("$main.ipynb")
rm -f "$main.py"    # Delete it to prevent jupytext conflicts
rm -f latexdefs.tex # Delete junk file that might be created

./test_Harmenbergs_method.sh || failed+=("the test of Harmenberg's method")

# MAX: execute sims showing near-constant growth of mean c and cov(c,p), Ω_{M[c]} and Ω_{cov},
# and the other notebooks
if [[ "$mode" == MAX ]]; then
    for nb in *.ipynb; do
        [[ "$nb" == "$main.ipynb" ]] && continue
        ipython "$nb" || failed+=("$nb")
    done
fi

if [[ ${#failed[@]} -gt 0 ]]; then
    printf '❌ Failed: %s\n' "${failed[@]}" >&2
    exit 1
fi
echo "✅ Computed results reproduced ($mode)"
