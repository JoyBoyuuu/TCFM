# Temporal-Coupled Flow Matching (TCFM)

Official research code and reproducibility package for **Temporal-Coupled
Flow Matching for Speech Continuation**.

TCFM adapts the continuous acoustic FlowHead of
[Flow-SLM](https://github.com/jjery2243542/flow-slm). Standard conditional
flow matching supervises velocity along **flow time**. TCFM analytically
reconstructs the clean endpoint tensor implied by that velocity and adds
finite-difference supervision along **speech time**. The original Flow-SLM
sampler and Mimi decoder are unchanged at inference.

This repository contains:

- the TCFM objective and prefix-anchored trajectory losses;
- lightweight FlowHead LoRA and full-FlowHead training;
- partial/full Transformer capacity ablations;
- deterministic LibriSpeech manifests;
- open-ended and oracle-semantic decoded evaluation;
- speaker, boundary, stability, WavLM, emotion2vec, Mimi q0, GenPPL,
  SALMon, sWUGGY, and sBLIMP evaluation code;
- generic one-GPU Slurm templates;
- aggregate outputs from the completed 24-run experiment.

No checkpoint, generated waveform, third-party dataset, or model cache is
committed. They are reconstructed or downloaded using the commands below.

## Method

Let the clean Mimi continuation tensor be

```text
Y = [y_1, ..., y_T] in R^(T x 512).
```

For frame-wise flow times `tau_i`, Flow-SLM samples

```text
x_tau_i = [1 - (1 - sigma_min) tau_i] x_0_i + tau_i y_i
u_i     = y_i - (1 - sigma_min) x_0_i.
```

The FlowHead predicts a velocity

```text
v_psi_i = F_psi(x_tau_i, tau_i, z_i),
```

and ordinary conditional flow matching minimizes

```text
L_CFM = mean_i ||v_psi_i - u_i||_2^2.
```

TCFM converts each velocity prediction into its implied endpoint:

```text
y_hat_i = x_tau_i + (1 - tau_i) v_psi_i - sigma_min x_0_i.
```

First- and second-order speech-time differences are

```text
Delta y_i   = y_i - y_(i-1)
Delta2 y_i  = y_i - 2 y_(i-1) + y_(i-2),
```

with analogous definitions for `y_hat`. The transition objective matches
motion, curvature, and movement direction:

```text
L_motion = mean_i ||Delta y_hat_i - Delta y_i||_2^2
L_curve  = mean_i ||Delta2 y_hat_i - Delta2 y_i||_2^2
L_dir    = mean_i [1 - cos(Delta y_hat_i, Delta y_i)]

L_transition = L_motion + 0.5 L_curve + 0.1 L_dir.
```

The prefix-anchored boundary loss applies the same geometry to the first
`K=16` continuation frames after prepending the last two observed prefix
endpoints. The final FlowHead objective is

```text
L_total = L_CFM + 0.1 L_transition + 0.1 L_boundary.
```

The reported campaign sets explicit velocity drift regularization to zero.
For the recommended adapter, only 488,448 FlowHead LoRA parameters are
trainable, or 0.0368% of the 1.328B-parameter system.

Implementation: [`endpoint_losses.py`](endpoint_losses.py),
[`tcfm_utils.py`](tcfm_utils.py), and
[`tools/training/train_tcfm_flowhead.py`](tools/training/train_tcfm_flowhead.py).

## Repository layout

```text
TCFM/
|-- endpoint_losses.py             # trajectory and prefix-boundary losses
|-- tcfm_utils.py                  # endpoint reconstruction, LoRA, dumps
|-- model.py, pipeline.py, ...     # Flow-SLM base implementation
|-- conf/1b_extended.yaml          # reported base configuration
|-- data/manifests/                # deterministic train/dev/test selections
|-- tools/data/                    # download audit and endpoint dumping
|-- tools/training/                # FlowHead and capacity trainers
|-- tools/evaluation/              # decoded and representation metrics
|-- tools/benchmarks/              # SALMon and ZeroSpeech scoring
|-- scripts/slurm/                 # portable one-GPU Slurm templates
|-- results/reported/              # latest aggregate tables and CIs
|-- docs/EVALUATION.md             # metric interpretation rules
`-- tests/                          # CPU unit tests
```

## Requirements

The reported environment used:

- Linux x86-64;
- Python 3.10;
- CUDA 12.4;
- PyTorch and TorchAudio 2.6.0;
- Transformers 4.50.3;
- one NVIDIA H100 80 GB per model job.

A GPU with 24 GB can run small inference or adapter experiments with reduced
batch size. Full Transformer variants are substantially more demanding; 80 GB
was used for the reported campaign.

Create the Conda environment:

```bash
git clone https://github.com/JoyBoyuuu/TCFM.git
cd TCFM
conda env create -f environment.yml
conda activate tcfm
```

If your cluster requires a different CUDA build, install matching PyTorch and
TorchAudio first, then run `pip install -r requirements.txt`.

Optional emotion2vec evaluation uses a separate environment because FunASR
and ModelScope can alter shared dependencies:

```bash
conda create -n tcfm-emotion python=3.10 -y
conda activate tcfm-emotion
pip install torch==2.6.0 torchaudio==2.6.0 \
  funasr modelscope huggingface_hub numpy scipy
```

## Download checkpoints and model caches

The Flow-SLM 1B-extended checkpoint is distributed by the Flow-SLM authors.
The helper uses their public Google Drive file and warms the Mimi/OpenELM
caches:

```bash
conda activate tcfm
python scripts/download_assets.py \
  --checkpoint-dir checkpoints \
  --cache-dir cache/huggingface \
  --with-evaluation
```

Expected checkpoint path:

```text
checkpoints/flow_slm_1b_extended.bin
```

The three formally evaluated TCFM FlowHead adapters are available on
[Hugging Face](https://huggingface.co/JoyBoyuuu/Temporal-Coupled-Flow-Matching-for-Speech-Continuation).
An identical, checksum-verified copy is maintained under the
[NYCU-MLLab account](https://huggingface.co/NYCU-MLLab/Temporal-Coupled-Flow-Matching-for-Speech-Continuation).
They are lightweight inference-only weights and still require the
Flow-SLM 1B-extended base checkpoint above. Download the recommended seed-42
adapter with:

```bash
python - <<'PY'
from huggingface_hub import hf_hub_download

path = hf_hub_download(
    repo_id="JoyBoyuuu/Temporal-Coupled-Flow-Matching-for-Speech-Continuation",
    filename="tcfm_adapter_seed_42.pt",
    local_dir="checkpoints/tcfm",
)
print(path)
PY
```

The Hub repository also provides seeds 1234 and 2026 plus a manifest with
SHA-256 checksums and exact best-validation steps.

Whisper weights are cached separately on first evaluation:

```bash
python -c "import whisper; whisper.load_model(\
  'large-v3-turbo', download_root='cache/whisper', device='cpu')"
```

For offline compute nodes, run all downloads on a data-transfer node first,
then export:

```bash
export HF_HOME="$PWD/cache/huggingface"
export TORCH_HOME="$PWD/cache/torch"
export HF_HUB_OFFLINE=1
export TRANSFORMERS_OFFLINE=1
```

## LibriSpeech data

The formal experiment uses official LibriSpeech:

| Purpose | Split | Selection |
| --- | --- | ---: |
| Fine-tuning | train-clean-100 | 4,096 eligible utterances |
| Validation | dev-clean | 256 eligible utterances |
| Evaluation | test-clean | all 859 utterances of at least 8 s |
| Evaluation | test-other | all 784 utterances of at least 8 s |

Every sample uses the first 3 seconds as prompt and the next 5 seconds as the
continuation target. Training and validation are selected deterministically
with seed 2027. Test splits are excluded from adaptation and checkpoint
selection.

Download, audit, and regenerate the manifests:

```bash
python tools/data/audit_librispeech_v2.py \
  --root data/torchaudio \
  --output_dir artifacts/data_audit \
  --required_sec 8 --train_size 4096 --valid_size 256 \
  --selection_seed 2027 --repair_and_download
```

The audio root used by the remaining commands is:

```bash
export AUDIO_ROOT="$PWD/data/torchaudio/LibriSpeech"
```

Verify the shipped manifests against the downloaded audio:

```bash
python scripts/verify_manifests.py \
  --manifest-dir data/manifests \
  --audio-root "$AUDIO_ROOT"
```

The expected counts are 4,096 train, 256 validation, 859 test-clean, and 784
test-other. The complete source split contains 28,539 train-clean-100
utterances; 24,682 satisfy the 8-second duration requirement.

## Quick CPU verification

Run the method, metric, statistics, and semantic-likelihood unit tests without
loading the 1B checkpoint:

```bash
pytest -q \
  tests/test_tcfm_prefix_boundary.py \
  tests/test_tcfm_redesign.py \
  tests/test_tcfm_v2.py \
  tests/test_tcfm_v2_audio_metrics.py \
  tests/test_tcfm_v2_stats.py \
  tests/test_semantic_benchmarks.py
```

Inspect the released aggregate experiment directly:

```bash
sed -n '1,240p' results/reported/TCFM_FINAL_ANALYSIS.md
```

## Build cached endpoint dumps

The FlowHead trainer uses cached frozen Mimi endpoints and Transformer
conditioning states. Dump construction is a GPU operation. On Slurm:

```bash
mkdir -p logs artifacts

sbatch --account=<account> --partition=<gpu-partition> \
  --export=ALL,PROJECT_DIR="$PWD",AUDIO_ROOT="$AUDIO_ROOT",\
MANIFEST="$PWD/data/manifests/train_4096.csv",\
OUTPUT="$PWD/artifacts/dump_train_4096.pt",\
SPLIT_NAME=train-clean-100,LIMIT=4096 \
  scripts/slurm/dump_1gpu.sbatch

sbatch --account=<account> --partition=<gpu-partition> \
  --export=ALL,PROJECT_DIR="$PWD",AUDIO_ROOT="$AUDIO_ROOT",\
MANIFEST="$PWD/data/manifests/dev_256.csv",\
OUTPUT="$PWD/artifacts/dump_dev_256.pt",\
SPLIT_NAME=dev-clean,LIMIT=256 \
  scripts/slurm/dump_1gpu.sbatch
```

The dumps are approximately 6.3 GB and 0.4 GB and are intentionally ignored
by Git.

## Train the recommended TCFM adapter

The final adapter configuration is:

- Flow-SLM 1B-extended;
- LoRA rank 4, alpha 8, dropout 0.05;
- batch size 8;
- learning rate `5e-5`, weight decay `1e-4`;
- 2,000 optimizer steps, validation every 100 steps;
- transition weight 0.1, boundary weight 0.1, drift weight 0;
- curvature weight 0.5, direction weight 0.1, boundary window 16 frames;
- training seeds 42, 1234, and 2026;
- independently seeded data ordering and flow-path noise.

Submit one run:

```bash
sbatch --account=<account> --partition=<gpu-partition> \
  --export=ALL,PROJECT_DIR="$PWD",SYSTEM=tcfm_adapter,\
METHOD=tcfm,PARAMETERIZATION=adapter,SEED=42,STEPS=2000 \
  scripts/slurm/train_flowhead_1gpu.sbatch
```

The inference-only best checkpoint is written to:

```text
runs/tcfm_adapter/seed_42/checkpoints/best_valid_total.pt
```

Train the capacity-matched CFM control by setting `SYSTEM=cfm_adapter` and
`METHOD=cfm`. For the reported full-FlowHead controls, set
`PARAMETERIZATION=full`.

## Reproduce the 24-run capacity campaign

The full matrix contains eight fine-tuned systems times three seeds:

| System | Trainable modules | Objective |
| --- | --- | --- |
| CFM full FlowHead | complete FlowHead | CFM |
| TCFM adapter | FlowHead LoRA | CFM + trajectory + boundary |
| TCFM full FlowHead | complete FlowHead | CFM + trajectory + boundary |
| TCFM last-1/2/4 | FlowHead + final Transformer blocks + semantic head | TCFM + CE + KL |
| TCFM last-2 CE-only | same as last-2 | TCFM + CE |
| TCFM full Transformer | FlowHead + all 28 blocks + semantic head | TCFM + CE + KL |

Export cluster settings and submit all 24 independent one-GPU jobs:

```bash
export AUDIO_ROOT="$PWD/data/torchaudio/LibriSpeech"
export SLURM_ACCOUNT=<account>
export SLURM_PARTITION=<gpu-partition>
bash scripts/submit_training_matrix.sh
```

Submitting more jobs increases campaign throughput but does not accelerate an
individual run because these trainers are single-GPU implementations.

## Inference

The reported decoder uses 32 Euler flow steps, 16 Mimi RVQ stages, acoustic
and semantic temperatures 0.8, top-p 0.95, and CFG scale 0.3.

Base smoke inference:

```bash
sbatch --account=<account> --partition=<gpu-partition> \
  --export=ALL,PROJECT_DIR="$PWD",AUDIO_ROOT="$AUDIO_ROOT",\
METHOD=base,LIMIT=10,PROTOCOL=open_ended \
  scripts/slurm/infer_1gpu.sbatch
```

TCFM adapter inference on the same prompts:

```bash
sbatch --account=<account> --partition=<gpu-partition> \
  --export=ALL,PROJECT_DIR="$PWD",AUDIO_ROOT="$AUDIO_ROOT",\
METHOD=tcfm_adapter,TRAINING_SEED=42,LIMIT=10,\
ADAPTATION_CKPT="$PWD/runs/tcfm_adapter/seed_42/checkpoints/best_valid_total.pt",\
PROTOCOL=open_ended \
  scripts/slurm/infer_1gpu.sbatch
```

Set `PROTOCOL=oracle_semantic` to supply the same ground-truth future q0
semantic sequence to every system. This controlled protocol isolates acoustic
realization from the model's open-ended choice of future content.

## Full decoded evaluation

Use the same prompt, training seed, inference seed, split, and decoding options
for every method. The formal protocol evaluates both:

1. `open_ended`: each system predicts semantic and acoustic futures;
2. `oracle_semantic`: each system receives identical future semantic tokens.

Create deterministic chunk manifests:

```bash
python tools/experiments/prepare_tcfm_redesign_jobs.py \
  --preset full \
  --preset_config docs/presets.yaml \
  --selected_root data/manifests \
  --output artifacts/jobs_full.tsv \
  --chunk_size 50
```

Each row is an independent one-GPU generation task. The formal `full` preset
uses all valid test prompts, seeds 42/1234/2026, and inference seeds
7001/7002/7003. For a cheaper check, use the `smoke` preset first.

After generation, run the following stages per chunk:

```bash
# Acoustic, speaker, boundary, stability, and WavLM features
python tools/evaluation/extract_tcfm_acoustic_features.py \
  --generated_csv <chunk>/per_sample_metrics.csv \
  --manifest data/manifests/test_clean_all_valid.csv \
  --audio_root "$AUDIO_ROOT" --output_dir <feature_dir> --split test_clean

# Open-ended transcript plausibility
python tools/evaluation/eval_generated_text_ppl.py \
  --input_csv <chunk>/per_sample_metrics.csv \
  --output_dir <genppl_dir> --model_name gpt2

# Oracle-semantic Mimi q0 realization
python tools/evaluation/eval_semantic_code_realization.py \
  --generated_csv <oracle_chunk>/per_sample_metrics.csv \
  --manifest data/manifests/test_clean_all_valid.csv \
  --audio_root "$AUDIO_ROOT" --output_dir <q0_dir>
```

Aggregate all feature directories for one protocol:

```bash
python tools/evaluation/aggregate_tcfm_redesign.py \
  --feature_dirs <feature_dir_1> <feature_dir_2> ... \
  --output_dir results/reproduced/full/open_ended \
  --base_method base --bootstrap_draws 2000 --seed 12345
```

This writes per-sample calibrated metrics, scalar summaries, prompt-paired
effects, means over training seeds, hierarchical paired 95% bootstrap
intervals, FSD tables, and speaker-drift plots.

## Metric interpretation

Read [`docs/EVALUATION.md`](docs/EVALUATION.md) before comparing systems. The
most important rules are:

- collapse and premature termination are operational rollout failures;
- speaker similarity is WavLM-SV cosine similarity between prompt and future;
- boundary distances are calibrated against natural within-utterance
  boundaries, so zero raw movement is not the target;
- WavLM and emotion2vec FSD are distributional, not frame-aligned, metrics;
- open-ended WER/CER against one recorded suffix are reference-matching
  diagnostics, not general intelligibility scores;
- oracle-semantic WER/CER and Mimi q0 agreement are controlled acoustic
  realization checks;
- the historical CSV field `semantic_q0_dtw_agreement` is normalized
  Levenshtein edit agreement, not classical continuous-feature DTW;
- SALMon, sWUGGY, and sBLIMP evaluate semantic-path preservation and do not
  directly measure FlowHead acoustic quality.

## Semantic preservation benchmarks

Download SALMon:

```bash
python tools/benchmarks/prepare_salmon.py \
  --output_root external_data/salmon --download
```

ZeroSpeech 2021 sLM21 lexical/syntactic evaluation requires the official
dataset and `zerospeech-benchmarks==0.9.4`:

```bash
python -m venv .venv-zrc
.venv-zrc/bin/pip install zerospeech-benchmarks==0.9.4

mkdir -p external_data/zerospeech/downloads
wget -c https://download.zerospeech.com/datasets/sLM21.dataset.zip \
  -O external_data/zerospeech/downloads/sLM21.dataset.zip
echo '713dd4c2c4ab266c846cb2804c8d9e12  external_data/zerospeech/downloads/sLM21.dataset.zip' | md5sum -c -
bash tools/benchmarks/import_zerospeech_slm21.sh

python tools/benchmarks/prepare_zerospeech_slm21.py \
  --dataset_root external_data/zerospeech/app/datasets/sLM21-dataset \
  --archive external_data/zerospeech/downloads/sLM21.dataset.zip \
  --archive_verified_md5 713dd4c2c4ab266c846cb2804c8d9e12 \
  --output_dir external_data/zerospeech/manifests
```

The semantic score is the unnormalized sum of first-future-head q0 log
probabilities. FlowHead-only systems may reuse Base scores only after exact
semantic-parameter hash equality; Transformer-unfrozen systems must be scored
independently.

## Reported experiment

The released experiment completed:

- 24/24 fine-tunes at 2,000 steps;
- three training seeds;
- 4,929 matched decoded prompts per system and protocol after filtering;
- 123,225 aggregate rows per protocol;
- 1,600 SALMon pairs, 40,000 sWUGGY test pairs, and 63,000 sBLIMP test pairs.

Selected results:

| Protocol / outcome | Base | Best reported TCFM | Effect |
| --- | ---: | ---: | ---: |
| Open-ended collapse | 3.408% | 1.555% (last-2) | -1.853 pp |
| Open-ended premature termination | 17.367% | 13.208% (full Transformer) | -4.159 pp |
| Open-ended speaker similarity | 0.909415 | 0.912781 (adapter) | +0.003367 |
| Open-ended WavLM FSD | 3.653 | 2.888 (last-1) | about -21% |
| Oracle q0 frame agreement | 0.65553 | 0.66977 (adapter) | +0.01424 |
| Oracle speaker similarity | 0.922003 | 0.923280 (adapter) | +0.001277 |
| Oracle WavLM FSD | 0.590 | 0.533 (adapter) | about -9.8% |

The recommended model is the TCFM adapter: it provides the cleanest combined
evidence for controlled q0 realization, speaker persistence, stability,
boundary log-mel distance, and distributional match while preserving the
semantic Transformer exactly. Larger variants improve selected metrics but do
not dominate consistently.

Complete aggregate results and caveats are in
[`results/reported/TCFM_FINAL_ANALYSIS.md`](results/reported/TCFM_FINAL_ANALYSIS.md).
The repository does not claim universal boundary improvement, better human
preference, or broad lexical/syntactic gains.

## Reproducibility checklist

- [x] Upstream Flow-SLM revision recorded in `NOTICE.md`.
- [x] Exact train/dev/test manifests included.
- [x] Data selection seed and durations documented.
- [x] Final objective weights and adapter hyperparameters documented.
- [x] Training, inference, and metric source included.
- [x] Three training seeds and inference seeds documented.
- [x] Prompt-paired hierarchical bootstrap implementation included.
- [x] Aggregate reported tables and completion audit included.
- [ ] Base/adaptation checkpoints are external large assets.
- [ ] Generated waveforms are omitted from GitHub.
- [ ] Formal blinded human listening remains future work.

## Attribution and citation

This is a derivative research implementation built on Flow-SLM. Read
[`NOTICE.md`](NOTICE.md) for upstream revision and redistribution details.
Please cite both the TCFM thesis/paper and Flow-SLM:

```bibtex
@article{chou2025flow,
  title   = {Flow-SLM: Joint Learning of Linguistic and Acoustic Information
             for Spoken Language Modeling},
  author  = {Chou, Ju-Chieh and Zhou, Jiawei and Livescu, Karen},
  journal = {arXiv preprint arXiv:2508.09350},
  year    = {2025}
}
```

Update the TCFM BibTeX entry here after the thesis or paper receives its final
bibliographic record.
