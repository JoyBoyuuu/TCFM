#!/bin/bash
set -euo pipefail

PROJECT_DIR=${PROJECT_DIR:-$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)}
ACCOUNT_ARGS=()
PARTITION_ARGS=()
[[ -z "${SLURM_ACCOUNT:-}" ]] || ACCOUNT_ARGS=(--account "$SLURM_ACCOUNT")
[[ -z "${SLURM_PARTITION:-}" ]] || PARTITION_ARGS=(--partition "$SLURM_PARTITION")
SEEDS=(42 1234 2026)

submit_flowhead() {
  local system=$1 method=$2 parameterization=$3 seed=$4
  sbatch "${ACCOUNT_ARGS[@]}" "${PARTITION_ARGS[@]}" \
    --export=ALL,PROJECT_DIR="$PROJECT_DIR",SYSTEM="$system",METHOD="$method",PARAMETERIZATION="$parameterization",SEED="$seed" \
    "$PROJECT_DIR/scripts/slurm/train_flowhead_1gpu.sbatch"
}

submit_capacity() {
  local system=$1 blocks=$2 kl=$3 seed=$4
  : "${AUDIO_ROOT:?Export AUDIO_ROOT before submitting capacity runs}"
  sbatch "${ACCOUNT_ARGS[@]}" "${PARTITION_ARGS[@]}" \
    --export=ALL,PROJECT_DIR="$PROJECT_DIR",AUDIO_ROOT="$AUDIO_ROOT",SYSTEM="$system",BLOCKS="$blocks",KL_WEIGHT="$kl",SEED="$seed" \
    "$PROJECT_DIR/scripts/slurm/train_capacity_1gpu.sbatch"
}

for seed in "${SEEDS[@]}"; do
  submit_flowhead cfm_full_flowhead cfm full "$seed"
  submit_flowhead tcfm_adapter tcfm adapter "$seed"
  submit_flowhead tcfm_full_flowhead tcfm full "$seed"
  submit_capacity tcfm_last1 1 0.1 "$seed"
  submit_capacity tcfm_last2 2 0.1 "$seed"
  submit_capacity tcfm_last2_ce_only 2 0.0 "$seed"
  submit_capacity tcfm_last4 4 0.1 "$seed"
  submit_capacity tcfm_full_transformer 28 0.1 "$seed"
done
