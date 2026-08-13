#!/bin/bash
#SBATCH --job-name=tcfm_infer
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
METHOD=${METHOD:-base}
MANIFEST=${MANIFEST:-$PROJECT_DIR/data/manifests/test_clean_all_valid.csv}
OUTPUT_DIR=${OUTPUT_DIR:-$PROJECT_DIR/outputs/$METHOD}
LIMIT=${LIMIT:-10}
INFER_SEED=${INFER_SEED:-7001}
TRAINING_SEED=${TRAINING_SEED:-0}
ADAPTATION_CKPT=${ADAPTATION_CKPT:-}
PROTOCOL=${PROTOCOL:-open_ended}
ADAPT_ARGS=()
PROTOCOL_ARGS=()
[[ -z "$ADAPTATION_CKPT" ]] || ADAPT_ARGS=(--adaptation_ckpt "$ADAPTATION_CKPT")
[[ "$PROTOCOL" != oracle_semantic ]] || PROTOCOL_ARGS=(--fixed_future_semantics)
mkdir -p "$PROJECT_DIR/logs" "$OUTPUT_DIR"
cd "$PROJECT_DIR"
eval "$(conda shell.bash hook)"
conda activate "$CONDA_ENV"
python tools/evaluation/eval_tcfm_decoded.py \
  --ckpt_path checkpoints/flow_slm_1b_extended.bin \
  --conf_path conf/1b_extended.yaml --method "$METHOD" \
  --training_seed "$TRAINING_SEED" --audio_root "$AUDIO_ROOT" \
  --manifest "$MANIFEST" --output_dir "$OUTPUT_DIR" --limit "$LIMIT" \
  --prefix_sec 3 --future_sec 5 --seed "$INFER_SEED" \
  --ode_steps 32 --temperature 0.8 --token_temperature 0.8 \
  --cfg_scale 0.3 --topp 0.95 --num_quantizers 16 \
  --whisper_cache "${WHISPER_CACHE:-$PROJECT_DIR/cache/whisper}" \
  "${ADAPT_ARGS[@]}" "${PROTOCOL_ARGS[@]}"
