import numpy as np
import torch
import torch.nn as nn

from tcfm_utils import configure_flowhead_trainable, load_flowhead_adaptation
from tools.evaluation.eval_tcfm_decoded import error_counts
from tools.evaluation.tcfm_redesign_metrics import frechet_distance
from tools.training.train_tcfm_capacity import semantic_losses


def test_full_flowhead_checkpoint_roundtrip():
    source = nn.Sequential(nn.Linear(3, 4), nn.SiLU(), nn.Linear(4, 3))
    configure_flowhead_trainable(source, "full")
    state = {key: value.detach().clone() + 0.25 for key, value in source.state_dict().items()}
    target = nn.Sequential(nn.Linear(3, 4), nn.SiLU(), nn.Linear(4, 3))
    info = load_flowhead_adaptation(
        target,
        {"parameterization": "full", "flowhead_state": state},
    )
    assert info["parameterization"] == "full"
    for name, value in target.state_dict().items():
        assert torch.equal(value, state[name])


def test_semantic_ce_prefers_correct_logits_and_kl_matches_teacher():
    tokens = torch.tensor([[[0], [1], [0]]])
    mask = torch.ones(1, 2, dtype=torch.bool)
    correct = torch.tensor([[[8.0, -8.0], [-8.0, 8.0]]])
    wrong = -correct
    correct_logits = torch.cat([correct, wrong], dim=-1)
    wrong_logits = torch.cat([wrong, correct], dim=-1)
    correct_ce, matching_kl = semantic_losses(correct_logits, correct_logits, tokens, mask, 2)
    wrong_ce, _ = semantic_losses(wrong_logits, correct_logits, tokens, mask, 2)
    assert correct_ce < wrong_ce
    assert matching_kl.abs() < 1e-6


def test_frechet_distance_is_zero_for_identical_features():
    features = np.asarray([[0.0, 1.0], [1.0, 0.0], [2.0, 1.0]])
    assert abs(frechet_distance(features, features)) < 1e-4


def test_asr_error_breakdown_and_empty_transcript_flag():
    metrics = error_counts("one two three", "one four")
    assert metrics["word_substitutions"] == 1
    assert metrics["word_deletions"] == 1
    assert metrics["word_insertions"] == 0
    assert metrics["transcript_length_ratio"] == 2 / 3
    assert metrics["asr_failure"] == 0
    assert error_counts("one two", "")["asr_failure"] == 1
