#!/bin/bash
#SBATCH --job-name=tcfm_dump
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=64G
#SBATCH --time=08:00:00
#SBATCH --output=logs/%x-%j.out
#SBATCH --error=logs/%x-%j.err

set -euo pipefail
PROJECT_DIR=${PROJECT_DIR:-$SLURM_SUBMIT_DIR}
CONDA_ENV=${CONDA_ENV:-tcfm}
AUDIO_ROOT=${AUDIO_ROOT:?Set AUDIO_ROOT to the LibriSpeech directory}
MANIFEST=${MANIFEST:-$PROJECT_DIR/data/manifests/train_4096.csv}
OUTPUT=${OUTPUT:-$PROJECT_DIR/artifacts/dump_train_4096.pt}
SPLIT_NAME=${SPLIT_NAME:-train-clean-100}
LIMIT=${LIMIT:-4096}
mkdir -p "$PROJECT_DIR/logs" "$(dirname "$OUTPUT")"
cd "$PROJECT_DIR"
eval "$(conda shell.bash hook)"
conda activate "$CONDA_ENV"
python tools/data/dump_tcfm_prefix_future.py \
  --ckpt_path checkpoints/flow_slm_1b_extended.bin \
  --conf_path conf/1b_extended.yaml \
  --audio_root "$AUDIO_ROOT" \
  --manifest "$MANIFEST" \
  --output "$OUTPUT" \
  --split_name "$SPLIT_NAME" \
  --prefix_sec 3 --future_sec 5 --min_future_sec 5 --limit "$LIMIT"
