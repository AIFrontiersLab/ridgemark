#!/usr/bin/env bash
set -euo pipefail
export CONTINUED_PRETRAINING_PIPELINE_CONFIG=${CONTINUED_PRETRAINING_PIPELINE_CONFIG:-config/development.toml}
PYTHONPATH=src exec python -m continued_pretraining_pipeline serve "$@"
