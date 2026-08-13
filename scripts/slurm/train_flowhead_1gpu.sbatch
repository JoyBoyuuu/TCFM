#!/bin/bash
#SBATCH --job-name=tcfm_train
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=64G
#SBATCH --time=12:00:00
#SBATCH --output=logs/%x-%j.out
#SBATCH --error=logs/%x-%j.err

set -euo pipefail
PROJECT_DIR=${PROJECT_DIR:-$SLURM_SUBMIT_DIR}
CONDA_ENV=${CONDA_ENV:-tcfm}
SYSTEM=${SYSTEM:-tcfm_adapter}
METHOD=${METHOD:-tcfm}
PARAMETERIZATION=${PARAMETERIZATION:-adapter}
SEED=${SEED:-42}
STEPS=${STEPS:-2000}
OUTPUT_DIR=${OUTPUT_DIR:-$PROJECT_DIR/runs/$SYSTEM/seed_$SEED/checkpoints}
mkdir -p "$PROJECT_DIR/logs" "$OUTPUT_DIR"
cd "$PROJECT_DIR"
eval "$(conda shell.bash hook)"
conda activate "$CONDA_ENV"
python tools/training/train_tcfm_flowhead.py \
  --dump_train artifacts/dump_train_4096.pt \
  --dump_valid artifacts/dump_dev_256.pt \
  --ckpt_path checkpoints/flow_slm_1b_extended.bin \
  --conf_path conf/1b_extended.yaml \
  --output_dir "$OUTPUT_DIR" \
  --method "$METHOD" --parameterization "$PARAMETERIZATION" \
  --lambda_transition 0.1 --lambda_boundary 0.1 --lambda_drift 0 \
  --curvature_weight 0.5 --direction_weight 0.1 --boundary_frames 16 \
  --lora_rank 4 --lora_alpha 8 --lora_dropout 0.05 \
  --batch_size 8 --steps "$STEPS" --eval_every 100 \
  --lr 5e-5 --weight_decay 1e-4 --seed "$SEED" --no-keep-step-checkpoints
