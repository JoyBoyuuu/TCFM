#!/usr/bin/env python3
"""Create path-free, inference-only TCFM adapter checkpoints for release."""

import argparse
import hashlib
import json
from pathlib import Path

import torch


SEEDS = (42, 1234, 2026)
EXPECTED_BEST_STEPS = {42: 2000, 1234: 1800, 2026: 1900}
CONFIG_KEYS = (
    "lora_rank",
    "lora_alpha",
    "lora_dropout",
    "lambda_transition",
    "lambda_boundary",
    "lambda_drift",
    "curvature_weight",
    "direction_weight",
    "boundary_frames",
    "trajectory_scale",
    "t_dist",
)


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def scalar_metrics(metrics):
    output = {}
    for key, value in (metrics or {}).items():
        if isinstance(value, (bool, int, float, str)) or value is None:
            output[key] = value
    return output


def export_checkpoint(source, destination, seed):
    payload = torch.load(source, map_location="cpu", weights_only=False)
    if payload.get("variant") != "tcfm":
        raise ValueError(f"{source}: expected variant=tcfm")
    if payload.get("parameterization") != "adapter":
        raise ValueError(f"{source}: expected parameterization=adapter")
    if int(payload.get("step", -1)) != EXPECTED_BEST_STEPS[seed]:
        raise ValueError(
            f"{source}: step={payload.get('step')} does not match the formal "
            f"best-validation step {EXPECTED_BEST_STEPS[seed]}"
        )
    state = payload.get("trainable_state") or payload.get("lora_state")
    if not isinstance(state, dict) or not state:
        raise ValueError(f"{source}: missing adapter state")
    state = {key: tensor.detach().cpu().contiguous() for key, tensor in state.items()}
    trainable_parameters = sum(tensor.numel() for tensor in state.values())
    if trainable_parameters != 488448:
        raise ValueError(
            f"{source}: expected 488448 adapter parameters, got {trainable_parameters}"
        )
    for key, tensor in state.items():
        if not torch.isfinite(tensor).all():
            raise ValueError(f"{source}: non-finite tensor {key}")

    source_args = payload.get("args", {})
    adapter_config = {key: source_args[key] for key in CONFIG_KEYS if key in source_args}
    exported = {
        "format_version": 1,
        "inference_only": True,
        "step": int(payload["step"]),
        "training_seed": seed,
        "variant": "tcfm",
        "parameterization": "adapter",
        "args": adapter_config,
        "trainable_state": state,
        "metrics": scalar_metrics(payload.get("metrics")),
        "base_model": "Flow-SLM 1B-extended",
        "source_checkpoint_sha256": sha256(source),
        "code_repository": "https://github.com/JoyBoyuuu/TCFM",
    }
    destination.parent.mkdir(parents=True, exist_ok=True)
    torch.save(exported, destination)
    return {
        "training_seed": seed,
        "best_validation_step": int(payload["step"]),
        "trainable_parameters": trainable_parameters,
        "file": destination.name,
        "bytes": destination.stat().st_size,
        "sha256": sha256(destination),
        "source_sha256": exported["source_checkpoint_sha256"],
        "adapter_config": adapter_config,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--source-root",
        type=Path,
        required=True,
        help="Directory containing seed_<seed>/checkpoints/best_valid_total.pt",
    )
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    records = []
    for seed in SEEDS:
        source = args.source_root / f"seed_{seed}" / "checkpoints" / "best_valid_total.pt"
        if not source.is_file():
            raise FileNotFoundError(source)
        destination = args.output_dir / f"tcfm_adapter_seed_{seed}.pt"
        records.append(export_checkpoint(source, destination, seed))

    manifest = {
        "model": "TCFM Flow-SLM 1B-extended adapters",
        "base_model_required": True,
        "base_model": "Flow-SLM 1B-extended",
        "code_repository": "https://github.com/JoyBoyuuu/TCFM",
        "checkpoints": records,
    }
    with (args.output_dir / "manifest.json").open("w") as handle:
        json.dump(manifest, handle, indent=2, sort_keys=True)
    print(json.dumps(manifest, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
