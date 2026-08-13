from tools.evaluation.analyze_tcfm_v2_results import (
    hierarchical_bootstrap,
    holm_adjust,
    paired_summary,
)


def rows(values):
    return {
        f"sample_{index}": {"sample_id": f"sample_{index}", "metric": str(value)}
        for index, value in enumerate(values)
    }


def test_paired_improvement_direction_for_lower_metric():
    summary, _ = paired_summary(rows([3, 4, 5]), rows([2, 3, 4]), "metric", "lower", 100, 7)
    assert summary["mean_improvement"] == 1.0
    assert summary["win_rate"] == 1.0


def test_paired_improvement_direction_for_higher_metric():
    summary, _ = paired_summary(rows([0.1, 0.2, 0.3]), rows([0.2, 0.3, 0.4]), "metric", "higher", 100, 7)
    assert abs(summary["mean_improvement"] - 0.1) < 1e-12
    assert summary["win_rate"] == 1.0


def test_hierarchical_bootstrap_respects_seed_level_pairing():
    result = hierarchical_bootstrap(
        {42: [1.0, 1.0], 1234: [2.0, 2.0], 2026: [3.0, 3.0]},
        iterations=500,
        random_seed=9,
    )
    assert result["mean_seed_effect"] == 2.0
    assert result["winning_seeds"] == 3
    assert result["hierarchical_ci_low"] > 0


def test_holm_adjustment_controls_the_family():
    rows_to_adjust = [
        {"bootstrap_two_sided_p": 0.01},
        {"bootstrap_two_sided_p": 0.03},
        {"bootstrap_two_sided_p": 0.2},
    ]
    holm_adjust(rows_to_adjust)
    assert abs(rows_to_adjust[0]["holm_adjusted_p"] - 0.03) < 1e-12
    assert abs(rows_to_adjust[1]["holm_adjusted_p"] - 0.06) < 1e-12
    assert abs(rows_to_adjust[2]["holm_adjusted_p"] - 0.2) < 1e-12
