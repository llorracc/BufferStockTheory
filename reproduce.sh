#!/bin/bash
# Reproduce the paper: its Python environment, its computed results (the figures), then its text.
#
#   ./reproduce.sh                   the same as --all
#   ./reproduce.sh --envt            build the Python environment from uv.lock (needs uv)
#   ./reproduce.sh --comp [min|max]  the computed results, in that environment. min, the default:
#                                    the main notebook's figures and HARK's test of Harmenberg's
#                                    method. max: also every other notebook (a lot of memory, hours)
#   ./reproduce.sh --docs            compile the paper, its appendices and slides (needs TeX Live)
#   ./reproduce.sh --all             --envt, then --comp min, then --docs
#   ./reproduce.sh --dry-run ...     show what would run, without running it
#
# Options combine, and run in the order above: ./reproduce.sh --comp min --docs
# It stops at the first step that fails.

scriptDir="$(dirname "$0")"
cd "$(realpath "$scriptDir")" || exit 1

usage() { sed -n '4,14p' "$0" | sed 's/^# \{0,1\}//'; }

envt=false comp="" docs=false dry=false
while [[ $# -gt 0 ]]; do
    case "$1" in
        --envt) envt=true ;;
        --comp)
            comp=min
            if [[ $# -gt 1 && "$2" != --* ]]; then
                comp="$(echo "$2" | tr '[:upper:]' '[:lower:]')"
                shift
            fi
            if [[ "$comp" != min && "$comp" != max ]]; then
                echo "--comp takes min or max, not '$comp'" >&2
                exit 1
            fi
            ;;
        --docs) docs=true ;;
        --all) envt=true; comp=min; docs=true ;;
        --dry-run) dry=true ;;
        -h | --help) usage; exit 0 ;;
        *) echo "Unknown option: $1" >&2; usage >&2; exit 1 ;;
    esac
    shift
done
# No step named: all of them
if ! $envt && [[ -z "$comp" ]] && ! $docs; then
    envt=true; comp=min; docs=true
fi

run() {
    echo "+ $*"
    $dry && return 0
    "$@" || { echo "❌ Failed: $*" >&2; exit 1; }
}

$envt && run ./reproduce/reproduce_environment_comp_uv.sh
[[ -n "$comp" ]] && run ./reproduce/computed.sh "$(echo "$comp" | tr '[:lower:]' '[:upper:]')" # Regenerate computed results (figs) needed for compiling paper
$docs && run ./reproduce/document.sh --quiet # Make latex document, figures, tables, etc
exit 0
