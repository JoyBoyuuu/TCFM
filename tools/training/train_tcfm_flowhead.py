import argparse
import copy
import hashlib
import json
import os
import platform
import random
import subprocess
import sys
from pathlib import Path

import munch
import numpy as np
import torch
import yaml
from torch.utils.data import DataLoader
from transformers import MimiModel

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from endpoint_losses import prefix_anchored_trajectory_loss
from tools.decoded_bridge.decoder_feature_loss import (
    decoder_feature_trajectory_loss,
    decoder_transformer_features,
    repeat_frame_mask,
)
from tcfm_utils import (
    TCFMDumpDataset,
    MatchedBatchStream,
    flow_endpoint_from_velocity,
    inject_lora,
    lora_state_dict,
    configure_flowhead_trainable,
    masked_mse,
    sample_flow_path,
    save_json,
    set_seed,
    tcfm_collate,
    tensor_fingerprint,
    trainable_state_dict,
)
from trainer import LanguageModeling


def load_flowhead(checkpoint, config, device):
    with open(config) as handle:
        conf = munch.munchify(yaml.safe_load(handle))
    model_args = type("Args", (), {})()
    model = LanguageModeling(model_args, conf)
    state = torch.load(checkpoint, map_location="cpu")
    if "epoch" in state:
        state = state["state_dict"]
    model.load_state_dict(state, strict=False)
    return model.loss_fn.net.to(device).float(), conf


def to_device(batch, device):
    return {key: value.to(device) if torch.is_tensor(value) else value for key, value in batch.items()}


def compute_losses(
    flowhead,
    base_flowhead,
    batch,
    args,
    sigma_min,
    resample_path=False,
    flow_generator=None,
    decoder_bridge=None,
    decoder_fraction=None,
):
    if resample_path:
        if flow_generator is None:
            raise ValueError("resampled training paths require an explicit flow generator")
        x0, tau, x_tau, target_velocity = sample_flow_path(
            batch["x1"], sigma_min, args.t_dist, flow_generator
        )
    else:
        x0 = batch["x0"]
        tau = batch["tau"]
        x_tau = batch["x_tau"]
        target_velocity = batch["u_gt"]
    velocity = flowhead(x_tau, tau, batch["z_t"])
    with torch.no_grad():
        base_velocity = base_flowhead(x_tau, tau, batch["z_t"])
    cfm = masked_mse(velocity, target_velocity, batch["mask"])
    drift = masked_mse(velocity, base_velocity, batch["mask"])
    endpoint = flow_endpoint_from_velocity(x_tau, tau, velocity, x0, sigma_min)
    trajectory = prefix_anchored_trajectory_loss(
        endpoint,
        batch["x1"],
        batch["mask"],
        batch["prefix_last_two"],
        boundary_frames=args.boundary_frames,
        curvature_weight=args.curvature_weight,
        direction_weight=args.direction_weight,
        q0_target=batch.get("q0_target") if args.method == "q0_tcfm" else None,
        q0_change_weight=args.q0_change_weight,
    )
    transition_weight = args.lambda_transition * args.trajectory_scale if args.method == "tcfm" else 0.0
    boundary_weight = args.lambda_boundary if args.method in {"tcfm", "q0_tcfm"} else 0.0
    boundary_weight = boundary_weight * args.trajectory_scale
    drift_weight = (
        args.lambda_drift
        if args.method in {"cfm_drift", "tcfm", "q0_tcfm", "decoder_tcfm"}
        else 0.0
    )
    total = cfm + drift_weight * drift
    total = total + transition_weight * trajectory["transition"] + boundary_weight * trajectory["boundary"]
    decoder_losses = {
        "decoder_feature_motion": total.new_tensor(0.0),
        "decoder_feature_curvature": total.new_tensor(0.0),
        "decoder_feature_total": total.new_tensor(0.0),
    }
    if args.method == "decoder_tcfm":
        if decoder_bridge is None:
            raise ValueError("decoder_tcfm requires a frozen Mimi decoder bridge")
        fraction = args.decoder_batch_fraction if decoder_fraction is None else decoder_fraction
        selected = max(1, min(endpoint.shape[0], int(round(endpoint.shape[0] * fraction))))
        future_frames = min(args.decoder_future_frames, endpoint.shape[1])
        chosen = slice(0, selected)
        mean = decoder_bridge["mean"].to(device=endpoint.device, dtype=endpoint.dtype)
        std = decoder_bridge["std"].to(device=endpoint.device, dtype=endpoint.dtype)
        predicted_raw = endpoint[chosen, :future_frames] * std + mean
        target_raw = batch["x1"][chosen, :future_frames] * std + mean
        prefix_raw = batch["prefix_last_two"][chosen] * std + mean
        predicted_input = torch.cat([prefix_raw, predicted_raw], dim=1)
        target_input = torch.cat([prefix_raw, target_raw], dim=1)
        input_mask = torch.cat(
            [
                torch.ones(selected, 2, dtype=torch.bool, device=endpoint.device),
                batch["mask"][chosen, :future_frames],
            ],
            dim=1,
        )
        predicted_features, _ = decoder_transformer_features(
            decoder_bridge["mimi"],
            predicted_input,
            num_quantizers=args.decoder_num_quantizers,
            straight_through=True,
        )
        with torch.no_grad():
            target_features, _ = decoder_transformer_features(
                decoder_bridge["mimi"],
                target_input,
                num_quantizers=args.decoder_num_quantizers,
                straight_through=False,
            )
        feature_mask = repeat_frame_mask(input_mask, predicted_features.shape[1])
        decoder_losses = decoder_feature_trajectory_loss(
            predicted_features,
            target_features,
            feature_mask,
            curvature_weight=args.decoder_curvature_weight,
        )
        total = total + args.lambda_decoder_feature * decoder_losses["decoder_feature_total"]
    return total, {
        "total": total,
        "cfm": cfm,
        "drift": drift,
        "endpoint_mse": masked_mse(endpoint, batch["x1"], batch["mask"]),
        **trajectory,
        **decoder_losses,
    }


@torch.no_grad()
def evaluate(flowhead, base_flowhead, loader, args, sigma_min, device, decoder_bridge=None):
    flowhead.eval()
    totals = {}
    count = 0
    for batch in loader:
        batch = to_device(batch, device)
        _, losses = compute_losses(
            flowhead,
            base_flowhead,
            batch,
            args,
            sigma_min,
            decoder_bridge=decoder_bridge,
            decoder_fraction=1.0,
        )
        for name, value in losses.items():
            totals[name] = totals.get(name, 0.0) + float(value.item())
        count += 1
    return {name: value / max(count, 1) for name, value in totals.items()}


def capture_rng_state():
    return {
        "python": random.getstate(),
        "numpy": np.random.get_state(),
        "torch_cpu": torch.get_rng_state(),
        "torch_cuda": torch.cuda.get_rng_state_all() if torch.cuda.is_available() else [],
    }


def restore_rng_state(state):
    random.setstate(state["python"])
    np.random.set_state(state["numpy"])
    torch.set_rng_state(state["torch_cpu"])
    if torch.cuda.is_available() and state.get("torch_cuda"):
        torch.cuda.set_rng_state_all(state["torch_cuda"])


def save_checkpoint(
    path,
    flowhead,
    optimizer,
    scheduler,
    batch_stream,
    flow_generator,
    args,
    metrics,
    history,
    sampling_trace,
    step,
    inference_only=False,
):
    trainable_state = trainable_state_dict(flowhead)
    flowhead_state = (
        {key: value.detach().cpu() for key, value in flowhead.state_dict().items()}
        if args.parameterization == "full"
        else None
    )
    payload = {
            "step": step,
            "variant": args.method,
            "parameterization": args.parameterization,
            "args": vars(args),
            "trainable_state": trainable_state,
            "lora_state": lora_state_dict(flowhead) if args.parameterization == "adapter" else {},
            "flowhead_state": flowhead_state,
            "metrics": metrics,
            "history": history,
            "sampling_trace": sampling_trace,
            "inference_only": inference_only,
        }
    if not inference_only:
        payload.update(
            {
                "optimizer_state": optimizer.state_dict(),
                "scheduler_state": scheduler.state_dict(),
                "batch_stream_state": batch_stream.state_dict(),
                "flow_generator_state": flow_generator.get_state(),
                "rng_state": capture_rng_state(),
            }
        )
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    try:
        torch.save(payload, temporary)
        os.replace(temporary, path)
    finally:
        if temporary.exists():
            temporary.unlink()


def git_commit():
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=REPO_ROOT, text=True, stderr=subprocess.DEVNULL
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dump_train", required=True)
    parser.add_argument("--dump_valid", required=True)
    parser.add_argument("--ckpt_path", default="checkpoints/flow_slm_1b_extended.bin")
    parser.add_argument("--conf_path", default="conf/1b_extended.yaml")
    parser.add_argument("--output_dir", required=True)
    parser.add_argument(
        "--method",
        choices=["cfm", "cfm_drift", "tcfm", "q0_tcfm", "decoder_tcfm"],
        required=True,
    )
    parser.add_argument("--parameterization", choices=["adapter", "full"], default="adapter")
    parser.add_argument("--lora_rank", type=int, default=4)
    parser.add_argument("--lora_alpha", type=int, default=8)
    parser.add_argument("--lora_dropout", type=float, default=0.05)
    parser.add_argument("--lambda_transition", type=float, default=0.1)
    parser.add_argument("--lambda_boundary", type=float, default=0.1)
    parser.add_argument("--lambda_drift", type=float, default=0.0)
    parser.add_argument("--trajectory_scale", type=float, default=1.0)
    parser.add_argument("--curvature_weight", type=float, default=0.5)
    parser.add_argument("--direction_weight", type=float, default=0.1)
    parser.add_argument("--boundary_frames", type=int, default=16)
    parser.add_argument("--q0_change_weight", type=float, default=0.25)
    parser.add_argument("--lambda_decoder_feature", type=float, default=0.75)
    parser.add_argument("--decoder_curvature_weight", type=float, default=0.5)
    parser.add_argument("--decoder_batch_fraction", type=float, default=0.25)
    parser.add_argument("--decoder_future_frames", type=int, default=13)
    parser.add_argument("--decoder_num_quantizers", type=int, default=16)
    parser.add_argument("--batch_size", type=int, default=8)
    parser.add_argument("--steps", type=int, default=2000)
    parser.add_argument("--eval_every", type=int, default=100)
    parser.add_argument("--lr", type=float, default=5e-5)
    parser.add_argument("--weight_decay", type=float, default=1e-4)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--data_seed", type=int, default=None)
    parser.add_argument("--flow_seed", type=int, default=None)
    parser.add_argument("--resume", default=None)
    parser.add_argument(
        "--keep-step-checkpoints", action=argparse.BooleanOptionalAction, default=True
    )
    args = parser.parse_args()

    args.data_seed = args.seed + 100 if args.data_seed is None else args.data_seed
    args.flow_seed = args.seed + 200 if args.flow_seed is None else args.flow_seed

    set_seed(args.seed)
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    base_flowhead, conf = load_flowhead(args.ckpt_path, args.conf_path, device)
    base_flowhead.eval()
    for parameter in base_flowhead.parameters():
        parameter.requires_grad = False
    flowhead = copy.deepcopy(base_flowhead)
    replaced = configure_flowhead_trainable(
        flowhead,
        args.parameterization,
        rank=args.lora_rank,
        alpha=args.lora_alpha,
        dropout=args.lora_dropout,
    )
    print(
        f"parameterization={args.parameterization} LoRA layers={len(replaced)} "
        f"trainable={sum(parameter.numel() for parameter in flowhead.parameters() if parameter.requires_grad):,}",
        flush=True,
    )

    decoder_bridge = None
    if args.method == "decoder_tcfm":
        if args.decoder_num_quantizers != 16:
            raise ValueError("matched decoded-aware training must use 16 Mimi codebooks")
        mimi = MimiModel.from_pretrained("kyutai/mimi", local_files_only=True).to(device).eval()
        for parameter in mimi.parameters():
            parameter.requires_grad = False
        decoder_bridge = {
            "mimi": mimi,
            "mean": torch.from_numpy(np.load(REPO_ROOT / "statistics/mimi_mean.npy")).float().view(1, 1, -1),
            "std": torch.from_numpy(np.load(REPO_ROOT / "statistics/mimi_std.npy")).float().view(1, 1, -1),
        }

    train_data = TCFMDumpDataset(args.dump_train)
    valid_data = TCFMDumpDataset(args.dump_valid)
    if args.method == "q0_tcfm" and not train_data.meta.get("has_q0_tokens", False):
        raise ValueError("q0_tcfm requires a token-aware dump")
    batch_stream = MatchedBatchStream(train_data, args.batch_size, args.data_seed)
    valid_loader = DataLoader(valid_data, batch_size=args.batch_size, shuffle=False, collate_fn=tcfm_collate)
    optimizer = torch.optim.AdamW(
        [parameter for parameter in flowhead.parameters() if parameter.requires_grad],
        lr=args.lr,
        weight_decay=args.weight_decay,
    )
    scheduler = torch.optim.lr_scheduler.LambdaLR(optimizer, lr_lambda=lambda _: 1.0)
    sigma_min = float(conf.optimizer.sigma_min)
    args.t_dist = str(conf.optimizer.t_dist)
    history = []
    sampling_trace = []
    best_total = float("inf")
    step = 0
    flow_generator = torch.Generator(device=device)
    flow_generator.manual_seed(args.flow_seed)
    if args.resume:
        payload = torch.load(args.resume, map_location="cpu", weights_only=False)
        if payload.get("inference_only", False):
            raise ValueError("resume requires last.pt; best_valid_total.pt is inference-only")
        resume_parameterization = payload.get(
            "parameterization", payload.get("args", {}).get("parameterization", "adapter")
        )
        if resume_parameterization != args.parameterization:
            raise ValueError(
                f"resume checkpoint parameterization={resume_parameterization} does not match "
                f"requested {args.parameterization}"
            )
        resume_state = payload.get("flowhead_state") or payload.get("trainable_state")
        if resume_state is None:
            resume_state = payload["lora_state"]
        flowhead.load_state_dict(resume_state, strict=False)
        optimizer.load_state_dict(payload["optimizer_state"])
        scheduler.load_state_dict(payload["scheduler_state"])
        batch_stream.load_state_dict(payload["batch_stream_state"])
        flow_generator.set_state(payload["flow_generator_state"])
        restore_rng_state(payload["rng_state"])
        step = int(payload["step"])
        history = list(payload.get("history", []))
        sampling_trace = list(payload.get("sampling_trace", []))
        if history:
            best_total = min(row["valid_total"] for row in history)

    metadata = {
        "args": vars(args),
        "git_commit": git_commit(),
        "command": " ".join(sys.argv),
        "python": sys.version,
        "platform": platform.platform(),
        "torch": torch.__version__,
        "cuda": torch.version.cuda,
        "cuda_visible_devices": os.environ.get("CUDA_VISIBLE_DEVICES", ""),
        "train_records": len(train_data),
        "valid_records": len(valid_data),
        "train_meta": train_data.meta,
        "valid_meta": valid_data.meta,
        "trainable_parameters": sum(parameter.numel() for parameter in flowhead.parameters() if parameter.requires_grad),
        "total_parameters": sum(parameter.numel() for parameter in flowhead.parameters()),
        "parameterization": args.parameterization,
        "lora_layers": replaced,
        "mimi_frozen": (
            all(not parameter.requires_grad for parameter in decoder_bridge["mimi"].parameters())
            if decoder_bridge is not None
            else None
        ),
    }
    save_json(output_dir / "training_metadata.json", metadata)

    while step < args.steps:
        batch = batch_stream.next()
        step += 1
        flowhead.train()
        batch = to_device(batch, device)
        batch_digest = hashlib.sha256("|".join(batch["utt_id"]).encode()).hexdigest()
        flow_state_digest = tensor_fingerprint(flow_generator.get_state())
        dropout_rng_state = (
            torch.cuda.get_rng_state(device) if device.type == "cuda" else torch.get_rng_state()
        )
        dropout_state_digest = tensor_fingerprint(dropout_rng_state)
        total, losses = compute_losses(
            flowhead,
            base_flowhead,
            batch,
            args,
            sigma_min,
            resample_path=True,
            flow_generator=flow_generator,
            decoder_bridge=decoder_bridge,
        )
        sampling_trace.append(
            {
                "step": step,
                "batch": batch_digest,
                "flow_rng_before": flow_state_digest,
                "dropout_rng_before": dropout_state_digest,
            }
        )
        optimizer.zero_grad(set_to_none=True)
        gradient_diagnostics = {}
        trainable = [parameter for parameter in flowhead.parameters() if parameter.requires_grad]
        if args.method == "decoder_tcfm" and (step % args.eval_every == 0 or step == args.steps):
            auxiliary_gradients = torch.autograd.grad(
                args.lambda_decoder_feature * losses["decoder_feature_total"],
                trainable,
                retain_graph=True,
                allow_unused=True,
            )
            cfm_gradients = torch.autograd.grad(
                losses["cfm"], trainable, retain_graph=True, allow_unused=True
            )
            auxiliary_norm_sq = total.new_tensor(0.0)
            cfm_norm_sq = total.new_tensor(0.0)
            gradient_dot = total.new_tensor(0.0)
            for auxiliary_gradient, cfm_gradient in zip(auxiliary_gradients, cfm_gradients):
                if auxiliary_gradient is not None:
                    auxiliary_norm_sq = auxiliary_norm_sq + auxiliary_gradient.float().square().sum()
                if cfm_gradient is not None:
                    cfm_norm_sq = cfm_norm_sq + cfm_gradient.float().square().sum()
                if auxiliary_gradient is not None and cfm_gradient is not None:
                    gradient_dot = gradient_dot + (auxiliary_gradient.float() * cfm_gradient.float()).sum()
            auxiliary_norm = auxiliary_norm_sq.sqrt()
            cfm_norm = cfm_norm_sq.sqrt()
            gradient_diagnostics = {
                "train_decoder_grad_norm": float(auxiliary_norm.item()),
                "train_cfm_grad_norm": float(cfm_norm.item()),
                "train_decoder_to_cfm_grad_ratio": float(
                    (auxiliary_norm / cfm_norm.clamp_min(1e-12)).item()
                ),
                "train_decoder_cfm_grad_cosine": float(
                    (gradient_dot / (auxiliary_norm * cfm_norm).clamp_min(1e-12)).item()
                ),
            }
        total.backward()
        torch.nn.utils.clip_grad_norm_(
            [parameter for parameter in flowhead.parameters() if parameter.requires_grad], 1.0
        )
        optimizer.step()
        scheduler.step()
        if step % args.eval_every == 0 or step == args.steps:
            metrics = evaluate(
                flowhead,
                base_flowhead,
                valid_loader,
                args,
                sigma_min,
                device,
                decoder_bridge=decoder_bridge,
            )
            row = {
                "step": step,
                "train_total": float(total.item()),
                "lr": scheduler.get_last_lr()[0],
                **{f"valid_{key}": value for key, value in metrics.items()},
                **gradient_diagnostics,
            }
            history.append(row)
            print(row, flush=True)
            save_json(
                output_dir / "summary.json",
                {"method": args.method, "args": vars(args), "history": history, "sampling_trace": sampling_trace},
            )
            checkpoint_args = (
                flowhead,
                optimizer,
                scheduler,
                batch_stream,
                flow_generator,
                args,
                metrics,
                history,
                sampling_trace,
                step,
            )
            if args.keep_step_checkpoints:
                save_checkpoint(output_dir / f"step_{step:06d}.pt", *checkpoint_args)
            save_checkpoint(output_dir / "last.pt", *checkpoint_args)
            if metrics["total"] < best_total:
                best_total = metrics["total"]
                save_checkpoint(
                    output_dir / "best_valid_total.pt", *checkpoint_args, inference_only=True
                )


if __name__ == "__main__":
    main()
