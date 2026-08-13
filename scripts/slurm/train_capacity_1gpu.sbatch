#!/bin/bash
#SBATCH --job-name=tcfm_capacity
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=12
#SBATCH --mem=128G
#SBATCH --time=24:00:00
#SBATCH --output=logs/%x-%j.out
#SBATCH --error=logs/%x-%j.err

set -euo pipefail
PROJECT_DIR=${PROJECT_DIR:-$SLURM_SUBMIT_DIR}
CONDA_ENV=${CONDA_ENV:-tcfm}
AUDIO_ROOT=${AUDIO_ROOT:?Set AUDIO_ROOT to the LibriSpeech directory}
SYSTEM=${SYSTEM:-tcfm_last1}
BLOCKS=${BLOCKS:-1}
KL_WEIGHT=${KL_WEIGHT:-0.1}
SEED=${SEED:-42}
STEPS=${STEPS:-2000}
OUTPUT_DIR=${OUTPUT_DIR:-$PROJECT_DIR/runs/$SYSTEM/seed_$SEED}
mkdir -p "$PROJECT_DIR/logs" "$OUTPUT_DIR"
cd "$PROJECT_DIR"
eval "$(conda shell.bash hook)"
conda activate "$CONDA_ENV"
python tools/training/train_tcfm_capacity.py \
  --train_manifest data/manifests/train_4096.csv \
  --valid_manifest data/manifests/dev_256.csv \
  --audio_root "$AUDIO_ROOT" \
  --ckpt_path checkpoints/flow_slm_1b_extended.bin \
  --conf_path conf/1b_extended.yaml \
  --output_dir "$OUTPUT_DIR" --transformer_blocks "$BLOCKS" \
  --lambda_trajectory 0.1 --lambda_boundary 0.1 \
  --curvature_weight 0.5 --direction_weight 0.1 --boundary_frames 16 \
  --alpha_semantic 1 --delta_kl "$KL_WEIGHT" \
  --flowhead_lr 5e-5 --transformer_lr 5e-6 --semantic_lr 5e-6 \
  --batch_size 1 --gradient_accumulation 8 \
  --steps "$STEPS" --eval_every 100 --valid_batches 8 \
  --train_limit 4096 --valid_limit 256 --seed "$SEED"
