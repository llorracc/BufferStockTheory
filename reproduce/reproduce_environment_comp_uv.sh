#!/bin/bash
# Build the Python environments that reproduce the paper's computed results, using uv.
#
# Two environments, in the repository's root, named for the operating system and processor
# (.venv-linux-x86_64, .venv-darwin-arm64, ...):
#   .venv-<os>-<arch>             the paper's: pyproject.toml lists the packages, uv.lock pins them
#   .venv-harmenberg-<os>-<arch>  HARK's test of Harmenberg's method, which needs an older HARK
#                                 (reproduce/harmenberg/pyproject.toml and its uv.lock)
# Each holds exactly the versions its uv.lock pins, on a CPython 3.9 that uv manages, so no Python
# or conda already on the machine plays a part. Each machine type gets its own environments, so a
# repository synced between machines never runs another machine's.
#
#   ./reproduce/reproduce_environment_comp_uv.sh        build them, or bring them up to date
#   source reproduce/reproduce_environment_comp_uv.sh   the same, then activate the paper's
#
# It needs uv: https://docs.astral.sh/uv/getting-started/installation/

# bst_sync <project directory> <environment>: install exactly what the project's uv.lock pins.
# --locked also stops if pyproject.toml has changed without uv.lock.
bst_sync() {
    (cd "$1" && UV_PROJECT_ENVIRONMENT="$2" uv sync --locked --managed-python --python 3.9)
}

bst_build_environment() {
    local root os arch
    root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)" || return 1
    if ! command -v uv >/dev/null 2>&1; then
        echo "❌ uv is not installed: see https://docs.astral.sh/uv/getting-started/installation/" >&2
        return 1
    fi
    os="$(uname -s | tr '[:upper:]' '[:lower:]')"
    arch="$(uname -m)"
    [[ "$arch" == aarch64 ]] && arch=arm64
    BST_VENV="$root/.venv-$os-$arch"
    BST_VENV_HARMENBERG="$root/.venv-harmenberg-$os-$arch"

    echo "Python environment: $BST_VENV"
    bst_sync "$root" "$BST_VENV" || { echo "❌ uv sync failed" >&2; return 1; }
    echo "Python environment for the test of Harmenberg's method: $BST_VENV_HARMENBERG"
    bst_sync "$root/reproduce/harmenberg" "$BST_VENV_HARMENBERG" || { echo "❌ uv sync failed" >&2; return 1; }
    export UV_PROJECT_ENVIRONMENT="$BST_VENV"
}

if [[ "${BASH_SOURCE[0]}" != "$0" ]]; then
    # Sourced: build them, then activate the paper's in the calling shell
    bst_build_environment && source "$BST_VENV/bin/activate" &&
        echo "✅ Activated: $(command -v python) ($(python --version 2>&1))"
else
    bst_build_environment || exit 1
    echo "✅ Ready. To use the paper's in this shell: source \"$BST_VENV/bin/activate\""
fi
