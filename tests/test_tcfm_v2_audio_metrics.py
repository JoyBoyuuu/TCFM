import torch

from tools.evaluation.eval_tcfm_decoded import _pitch, decoded_trajectory_metrics


def test_energy_gated_pitch_marks_tone_voiced_and_silence_unvoiced():
    sample_rate = 24000
    time = torch.arange(sample_rate // 2) / sample_rate
    tone = (0.1 * torch.sin(2 * torch.pi * 220 * time)).unsqueeze(0)
    silence = torch.zeros_like(tone)
    _, tone_voiced = _pitch(tone, sample_rate)
    _, silence_voiced = _pitch(silence, sample_rate)
    assert tone_voiced.any()
    assert not silence_voiced.any()


def test_decoded_boundary_metrics_compare_audible_generated_splice():
    sample_rate = 24000
    time = torch.arange(sample_rate // 2) / sample_rate
    tone_220 = (0.1 * torch.sin(2 * torch.pi * 220 * time)).unsqueeze(0)
    tone_330 = (0.1 * torch.sin(2 * torch.pi * 330 * time)).unsqueeze(0)
    identical = decoded_trajectory_metrics(
        tone_220,
        tone_220,
        tone_220,
        tone_220,
        sample_rate,
    )
    assert identical["boundary_mfcc_transition_error"] < 1e-6
    assert identical["boundary_log_f0_transition_error"] < 1e-6
    assert identical["boundary_voiced_unvoiced_mismatch"] == 0.0

    changed = decoded_trajectory_metrics(
        tone_220,
        tone_220,
        tone_330,
        tone_220,
        sample_rate,
    )
    assert changed["boundary_log_f0_transition_error"] > 0.1
