"""Validate that a resumable PyTorch training checkpoint is complete."""

import argparse
from pathlib import Path

import torch


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("checkpoint", type=Path)
    args = parser.parse_args()

    payload = torch.load(args.checkpoint, map_location="cpu", weights_only=False)
    if not isinstance(payload, dict):
        raise TypeError("checkpoint payload is not a dictionary")
    if payload.get("inference_only", False):
        raise ValueError("checkpoint is inference-only and cannot be resumed")
    if "step" not in payload:
        raise KeyError("checkpoint has no training step")
    if "optimizer_state" not in payload:
        raise KeyError("checkpoint has no optimizer state")
    print(f"valid resumable checkpoint: {args.checkpoint} step={payload['step']}")


if __name__ == "__main__":
    main()

