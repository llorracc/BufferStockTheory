#!/bin/bash
# Run HARK's test of Harmenberg's method (the permanent-income-neutral measure) in its own Python
# environment, .venv-harmenberg-<os>-<arch>, built (or brought up to date) first from
# reproduce/harmenberg/uv.lock. That environment has HARK 95494d87, where the test passes; the
# paper's own HARK fails it.

cd "$(dirname "$0")" || exit 1
# shellcheck source=../../reproduce/reproduce_environment_comp_uv.sh
source ../../reproduce/reproduce_environment_comp_uv.sh || exit 1

# Execute only the test of Harmenberg's method
"$BST_VENV_HARMENBERG/bin/python" -m pytest -p no:cacheprovider --log-cli-level=DEBUG \
    --pyargs HARK.ConsumptionSaving.tests.test_IndShockConsumerType -k test_Harmenbergs_method
