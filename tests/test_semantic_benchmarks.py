import csv
import json
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch

import torch
import torch.nn as nn

from tools.benchmarks.combine_semantic_score_chunks import main as combine_main
from tools.benchmarks.prepare_zerospeech_slm21 import main as prepare_zero_main
from tools.benchmarks.semantic_likelihood import (
    q0_sequence_log_likelihood,
    semantic_parameter_hashes,
)
from tools.benchmarks.share_semantic_scores import main as share_main, share_scores
from tools.benchmarks.score_semantic_audio import score_batch


class TinyPipeline(nn.Module):
    def __init__(self):
        super().__init__()
        self.ssl_model = nn.Linear(2, 2)
        self.decoder = nn.Module()
        self.decoder.context = nn.Linear(2, 2)
        self.decoder.aux_output_proj = nn.Linear(2, 3)
        self.decoder.output_proj = nn.Linear(2, 2)


class TinyModel(nn.Module):
    def __init__(self):
        super().__init__()
        self.gslm_pipeline = TinyPipeline()


def write_csv(path, rows):
    with open(path, "w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def test_q0_score_uses_first_future_head_and_excludes_eos():
    # The second two classes are a deliberately wrong second future head.
    logits = torch.tensor([[[8.0, -8.0, -8.0, 8.0], [-8.0, 8.0, 8.0, -8.0]]])
    tokens = torch.tensor([[[0], [1]]])
    mask = torch.ones(1, 2, dtype=torch.bool)
    score, count, _, valid = q0_sequence_log_likelihood(logits, tokens, mask, 2, 2)
    assert count.item() == 2
    assert valid.all()
    assert score.item() > -1e-4

    tokens[0, 1, 0] = 12  # EOS/special token is outside the q0 codebook.
    score_without_eos, count_without_eos, _, _ = q0_sequence_log_likelihood(
        logits, tokens, mask, 2, 2
    )
    assert count_without_eos.item() == 1
    assert score_without_eos.item() > -1e-4


def test_audio_scores_do_not_share_a_padded_model_batch():
    seen_shapes = []

    def fake_score_waveforms(model, waveforms, relative_lengths):
        seen_shapes.append(tuple(waveforms.shape))
        assert relative_lengths.tolist() == [1.0]
        score = waveforms.float().sum(dim=1)
        count = torch.tensor([waveforms.shape[1]])
        return score, count, None, None

    batch = [("short", torch.ones(3)), ("long", torch.ones(7))]
    with patch(
        "tools.benchmarks.score_semantic_audio.score_waveforms",
        side_effect=fake_score_waveforms,
    ):
        ids, scores, counts = score_batch(object(), batch, torch.device("cpu"))
    assert ids == ["short", "long"]
    assert scores.tolist() == [3.0, 7.0]
    assert counts.tolist() == [3, 7]
    assert seen_shapes == [(1, 3), (1, 7)]


def test_semantic_hash_ignores_flowhead_but_detects_transformer_change():
    model = TinyModel()
    original = semantic_parameter_hashes(model)["overall_sha256"]
    with torch.no_grad():
        model.gslm_pipeline.decoder.output_proj.weight.add_(1.0)
    assert semantic_parameter_hashes(model)["overall_sha256"] == original
    with torch.no_grad():
        model.gslm_pipeline.decoder.context.weight.add_(1.0)
    assert semantic_parameter_hashes(model)["overall_sha256"] != original


def test_chunk_combine_is_manifest_complete():
    with tempfile.TemporaryDirectory() as temporary:
        tmp_path = Path(temporary)
        manifest = tmp_path / "manifest.csv"
        write_csv(manifest, [{"audio_id": "a"}, {"audio_id": "b"}])
        chunks = []
        for index, audio_id in enumerate(("a", "b")):
            chunk = tmp_path / f"chunk_{index}"
            chunk.mkdir()
            write_csv(
                chunk / "per_audio_scores.csv",
                [{"audio_id": audio_id, "semantic_log_likelihood": -index, "method": "base", "training_seed": 0}],
            )
            (chunk / "semantic_hash.json").write_text(json.dumps({"overall_sha256": "same"}))
            chunks.append(chunk)
        output = tmp_path / "combined"
        argv = ["combine", "--manifest", str(manifest)]
        for chunk in chunks:
            argv.extend(["--input_dir", str(chunk)])
        argv.extend(["--output_dir", str(output)])
        previous = sys.argv
        try:
            sys.argv = argv
            combine_main()
        finally:
            sys.argv = previous
        summary = json.loads((output / "summary.json").read_text())
        assert summary["completed"] == 2
        assert summary["missing"] == 0


def test_score_sharing_requires_equal_hash():
    with tempfile.TemporaryDirectory() as temporary:
        tmp_path = Path(temporary)
        source = tmp_path / "base"
        source.mkdir()
        write_csv(source / "per_audio_scores.csv", [{"audio_id": "a", "semantic_log_likelihood": -1.0}])
        (source / "scores.txt").write_text("a -1.0\n")
        (source / "summary.json").write_text(json.dumps({"completed": 1}))
        (source / "semantic_hash.json").write_text(json.dumps({"overall_sha256": "equal"}))
        target_hash = tmp_path / "target.json"
        target_hash.write_text(json.dumps({"overall_sha256": "equal"}))
        output = tmp_path / "shared"
        previous = sys.argv
        try:
            sys.argv = [
                "share",
                "--source_dir",
                str(source),
                "--target_hash",
                str(target_hash),
                "--output_dir",
                str(output),
                "--target_method",
                "tcfm_adapter",
                "--training_seed",
                "42",
            ]
            share_main()
        finally:
            sys.argv = previous
        assert json.loads((output / "summary.json").read_text())["hash_equality_asserted"]


def test_score_sharing_rejects_hash_mismatch():
    with tempfile.TemporaryDirectory() as temporary:
        root = Path(temporary)
        source = root / "source"
        source.mkdir()
        write_csv(source / "per_audio_scores.csv", [{"audio_id": "a", "semantic_log_likelihood": -1}])
        (source / "scores.txt").write_text("a -1\n")
        (source / "summary.json").write_text("{}")
        (source / "semantic_hash.json").write_text(json.dumps({"overall_sha256": "base"}))
        target = root / "target_hash.json"
        target.write_text(json.dumps({"overall_sha256": "changed"}))
        try:
            share_scores(source, target, root / "output", "changed_model", 42)
        except AssertionError:
            return
        raise AssertionError("mismatched semantic hashes were incorrectly accepted")


def test_zerospeech_manifest_uses_official_index_and_gold():
    with tempfile.TemporaryDirectory() as temporary:
        root = Path(temporary)
        subsets = {}
        for task in ("lexical", "syntactic"):
            for split in ("dev", "test"):
                key = f"{task}_{split}"
                audio = root / key / f"{key}_item.wav"
                gold = root / key / "gold.csv"
                audio.parent.mkdir(parents=True)
                audio.write_bytes(b"RIFF")
                gold.write_text("filename,correct\n")
                subsets[key] = {
                    "items": {
                        "wav_list": {"files_list": [str(audio.relative_to(root))]},
                        "gold": {"file": str(gold.relative_to(root))},
                    }
                }
        (root / "index.json").write_text(json.dumps({"subsets": subsets}))
        output = root / "manifests"
        previous = sys.argv
        try:
            sys.argv = [
                "prepare_zero",
                "--dataset_root",
                str(root),
                "--output_dir",
                str(output),
            ]
            prepare_zero_main()
        finally:
            sys.argv = previous
        ready = json.loads((output / "READY.json").read_text())
        assert ready["counts"] == {
            "lexical_dev": 1,
            "lexical_test": 1,
            "syntactic_dev": 1,
            "syntactic_test": 1,
        }
