import copy

import torch
import torch.nn as nn

from endpoint_losses import prefix_anchored_trajectory_loss
from tcfm_utils import (
    LoRALinear,
    MatchedBatchStream,
    flow_endpoint_from_velocity,
    inject_lora,
    sample_flow_path,
    tcfm_collate,
)


def make_record(utterance_id, length=4, dim=3):
    x1 = torch.arange(length * dim, dtype=torch.float32).reshape(length, dim)
    return {
        "utt_id": utterance_id,
        "length": length,
        "prefix_last_two": torch.zeros(2, dim),
        "x1": x1,
        "x0": torch.zeros_like(x1),
        "tau": torch.zeros(length),
        "x_tau": torch.zeros_like(x1),
        "z_t": torch.zeros_like(x1),
        "u_gt": x1.clone(),
    }


def test_endpoint_identity():
    generator = torch.Generator().manual_seed(7)
    x1 = torch.randn(2, 5, 4, generator=generator)
    x0, tau, x_tau, velocity = sample_flow_path(x1, 1e-5, "logit_normal", generator)
    endpoint = flow_endpoint_from_velocity(x_tau, tau, velocity, x0, 1e-5)
    assert torch.allclose(endpoint, x1, atol=2e-6)


def test_endpoint_gradient_reaches_velocity_parameter():
    parameter = nn.Parameter(torch.tensor(0.25))
    x_tau = torch.ones(1, 3, 2)
    tau = torch.full((1, 3), 0.4)
    x0 = torch.zeros_like(x_tau)
    velocity = parameter * torch.ones_like(x_tau)
    endpoint = flow_endpoint_from_velocity(x_tau, tau, velocity, x0, 1e-5)
    endpoint.square().mean().backward()
    assert parameter.grad is not None
    assert parameter.grad.abs().item() > 0


def test_prefix_boundary_uses_prefix_last_to_future_first():
    prefix = torch.tensor([[[0.0], [1.0]]])
    reference = torch.tensor([[[3.0], [6.0], [10.0]]])
    estimate = torch.tensor([[[4.0], [6.0], [10.0]]])
    mask = torch.ones(1, 3, dtype=torch.bool)
    losses = prefix_anchored_trajectory_loss(
        estimate,
        reference,
        mask,
        prefix,
        boundary_frames=1,
        curvature_weight=0.0,
        direction_weight=0.0,
    )
    # Predicted prefix->future displacement is 3; target is 2.
    assert torch.allclose(losses["boundary_motion"], torch.tensor(1.0))


def test_motion_and_curvature_indexing():
    prefix = torch.zeros(1, 2, 1)
    reference = torch.tensor([[[0.0], [1.0], [3.0]]])
    estimate = torch.tensor([[[0.0], [2.0], [3.0]]])
    mask = torch.ones(1, 3, dtype=torch.bool)
    losses = prefix_anchored_trajectory_loss(estimate, reference, mask, prefix)
    assert torch.allclose(losses["motion"], torch.tensor(1.0))
    assert torch.allclose(losses["curvature"], torch.tensor(2.0))


def test_padding_and_sequence_lengths():
    records = [make_record("a", length=2), make_record("b", length=4)]
    batch = tcfm_collate(records)
    assert batch["x1"].shape == (2, 4, 3)
    assert batch["lengths"].tolist() == [2, 4]
    assert batch["mask"].tolist() == [[True, True, False, False], [True, True, True, True]]

    estimate = batch["x1"].clone()
    reference = batch["x1"].clone()
    estimate[0, 2:] = 1000
    losses = prefix_anchored_trajectory_loss(
        estimate, reference, batch["mask"], batch["prefix_last_two"]
    )
    for value in losses.values():
        assert torch.allclose(value, torch.zeros_like(value), atol=1e-7)


def test_per_update_flow_draws_change_and_pairs_match():
    x1 = torch.randn(2, 5, 4)
    first = torch.Generator().manual_seed(99)
    second = torch.Generator().manual_seed(99)
    draw_a1 = sample_flow_path(x1, 1e-5, "logit_normal", first)
    draw_b1 = sample_flow_path(x1, 1e-5, "logit_normal", second)
    draw_a2 = sample_flow_path(x1, 1e-5, "logit_normal", first)
    draw_b2 = sample_flow_path(x1, 1e-5, "logit_normal", second)
    for left, right in zip(draw_a1, draw_b1):
        assert torch.equal(left, right)
    for left, right in zip(draw_a2, draw_b2):
        assert torch.equal(left, right)
    assert not torch.equal(draw_a1[0], draw_a2[0])
    assert not torch.equal(draw_a1[1], draw_a2[1])


def test_matched_batch_streams_and_resume():
    dataset = [make_record(str(index), length=3) for index in range(11)]
    cfm = MatchedBatchStream(dataset, batch_size=4, seed=123)
    tcfm = MatchedBatchStream(dataset, batch_size=4, seed=123)
    assert cfm.next()["utt_id"] == tcfm.next()["utt_id"]
    state = copy.deepcopy(cfm.state_dict())
    expected = cfm.next()["utt_id"]
    resumed = MatchedBatchStream(dataset, batch_size=4, seed=999)
    resumed.load_state_dict(state)
    assert resumed.next()["utt_id"] == expected


def test_flow_generator_resume():
    x1 = torch.randn(1, 3, 2)
    generator = torch.Generator().manual_seed(456)
    sample_flow_path(x1, 1e-5, "uniform", generator)
    state = generator.get_state()
    expected = sample_flow_path(x1, 1e-5, "uniform", generator)
    resumed = torch.Generator().manual_seed(0)
    resumed.set_state(state)
    actual = sample_flow_path(x1, 1e-5, "uniform", resumed)
    for left, right in zip(expected, actual):
        assert torch.equal(left, right)


def test_lora_only_parameters_are_trainable():
    model = nn.Sequential(nn.Linear(4, 8), nn.ReLU(), nn.Linear(8, 3))
    replaced = inject_lora(model, rank=2, alpha=4, dropout=0.0)
    assert replaced == ["0", "2"]
    assert isinstance(model[0], LoRALinear)
    trainable = [name for name, parameter in model.named_parameters() if parameter.requires_grad]
    assert trainable
    assert all("lora_" in name for name in trainable)
    assert all(not parameter.requires_grad for name, parameter in model.named_parameters() if "base_linear" in name)

