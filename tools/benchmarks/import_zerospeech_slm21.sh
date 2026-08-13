#!/bin/bash
set -euo pipefail
WORKDIR=${WORKDIR:-"$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"}
PROJECT_DIR=${PROJECT_DIR:-$WORKDIR}
DATA_ROOT=$PROJECT_DIR/external_data/zerospeech
ARCHIVE=$DATA_ROOT/downloads/sLM21.dataset.zip
APP_DIR=$DATA_ROOT/app
TMP_DIR=$DATA_ROOT/tmp
ZRC=${ZRC:-$PROJECT_DIR/.venv-zrc/bin/zrc}
export APP_DIR TMP_DIR
mkdir -p "$TMP_DIR" "$DATA_ROOT/logs"
[[ -s "$ARCHIVE" && -x "$ZRC" ]]
if [[ ! -s "$APP_DIR/repo.json" ]]; then
  "$ZRC" version >/dev/null
fi
[[ -s "$APP_DIR/repo.json" ]]
# zrc 0.9.4 probes online when repo.json is recent; the repository metadata was
# already cached on the login node, so keep this data-only import offline.
touch -d '8 days ago' "$APP_DIR/repo.json"
"$ZRC" datasets:import "$ARCHIVE" 2>&1 \
  | tee "$DATA_ROOT/logs/zrc_import.log"
[[ -s "$APP_DIR/datasets/sLM21-dataset/index.json" ]] || \
  find "$APP_DIR/datasets/sLM21-dataset" -name index.json -type f | rg -q .
