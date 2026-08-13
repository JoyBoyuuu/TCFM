# Evaluation Protocol

## Claims and metrics

| Claim | Primary evidence | Required interpretation |
| --- | --- | --- |
| Prompt-to-continuation speaker preservation | WavLM-SV cosine similarity, drift slope, final-minus-initial similarity | Higher whole-segment similarity and a less negative drift trajectory indicate better preservation. |
| Boundary naturalness | 200/500 ms WavLM, speaker, log-mel, energy, and valid voiced-pair F0 jumps calibrated against real internal LibriSpeech boundaries | Prefer proximity to the natural distribution, not an indiscriminately small raw jump. |
| Temporal stability | WavLM velocity/acceleration spikes, silence, repeated-pattern and collapse rates calibrated against natural futures | Lower abnormality relative to natural speech is evidence; globally smaller motion can indicate over-smoothing. |
| Distributional acoustic match | WavLM Fréchet Speech Distance (FSD), emotion2vec FSD | These compare generated and natural future distributions and are not frame-level continuity scores. |
| Open-ended linguistic plausibility | ASR transcript genPPL, degeneration diagnostics | genPPL is a transcript-level diagnostic and depends on the fixed ASR and text LM. |
| Controlled acoustic realization | Oracle-semantic WER/CER and Mimi q0 re-encoding agreement | Valid because all systems receive the same known future semantic sequence. |
| Semantic-model preservation | sWUGGY and sBLIMP pairwise semantic likelihood | Lexical/syntactic preference only; FlowHead-only systems should remain effectively unchanged. |

## WER/CER rule

In open-ended continuation, `suffix_reference_wer` and `suffix_reference_cer` compare against one recorded suffix. They measure reference-suffix agreement and must not be presented as general intelligibility. The primary WER/CER table is `oracle_semantic_acoustic_realization`, where all systems receive identical ground-truth future semantic tokens. For formal runs, the future reference text comes from the LibriSpeech manual transcript split at the 3 s boundary with the torchaudio MMS forced aligner. Whisper-on-reference text is allowed only as an explicitly labeled smoke fallback.

## Models

- Speaker: `microsoft/wavlm-base-plus-sv`, independently fine-tuned for speaker verification.
- Acoustic representation: torchaudio WavLM Base frame features.
- Prosodic/affective representation: `emotion2vec/emotion2vec_plus_seed` through the official FunASR interface.
- Text LM: fixed GPT-2 for all generated transcripts.
- ASR: fixed Whisper `large-v3-turbo` for all systems.
- Codec re-encoder: frozen `kyutai/mimi`.

All model revisions and cache paths are retained in run configs/logs. Replace a model only by starting a new named experiment; do not mix feature backends inside one table.

## Statistical unit

Prompts and inference seeds are matched across systems. Report per-sample rows, per-training-seed summaries, mean/median/SD, prompt-level paired differences against Base, and 95% paired bootstrap confidence intervals. Training seeds are not collapsed before prompt pairing. Final tables report all three seeds, never only the best seed.

## External semantic benchmarks

The official SALMon `all` config is stored offline as 1,600 positive/negative
pairs (3,200 audio files, eight tasks). The official ZeroSpeech 2021 sLM21
dataset supplies sWUGGY (`lexical`) and sBLIMP (`syntactic`) dev/test audio and
gold pair metadata. No synthetic audio, labels, or placeholder scores are used.
All SALMon files are 16 kHz and both members of every pair use the same
deterministic mono/resample path to Flow-SLM's 24 kHz input rate.

All three benchmarks use the same Flow-SLM-compatible score. For waveform
\(w\), frozen Mimi returns continuous frames and q0 targets. The continuous
frames are teacher-forced through the causal Transformer, and the first
future-token prediction head gives

\[
S(w)=\sum_{t\in\mathcal V(w)}
\log p_\theta(q_{0,t}\mid h_{<t}),
\]

where \(\mathcal V(w)\) excludes padding, EOS, and special tokens. The sum is
not length normalized. This path does not call the FlowHead, perform ODE
sampling, use ASR, or read text. SALMon marks a pair correct when
\(S(w^+)>S(w^-)\); ZeroSpeech's official scorer performs the lexical and
syntactic pair ranking.

Each WAV is forwarded independently through Mimi and the Transformer. Flow-SLM
derives token lengths by rounding relative waveform lengths against the padded
batch length, so forwarding variable-length benchmark audio together can change
the number of valid q0 targets and the resulting likelihood. The command-line
`batch_size` only groups file loading and failure handling; it does not create a
shared padded model batch.

Semantic-side hashes include Mimi, Transformer/context, token conditioning,
and the semantic predictor, while excluding only `decoder.output_proj`
(FlowHead) and loss aliases. CFM full-FlowHead, TCFM adapter, and TCFM
full-FlowHead may share Base scores only after exact hash equality. Systems
that unfreeze Transformer blocks are rescored independently for every training
seed. Hashes are computed from the loaded FP32 checkpoint state before the
BF16 inference cast, so small checkpoint differences cannot disappear through
quantization.

Standard SALMon and sWUGGY/sBLIMP are semantic-likelihood preservation or
regression diagnostics. They are not direct evidence that TCFM improves decoded
acoustic trajectories; those claims use the output-level boundary, speaker,
drift, WavLM FSD, and acoustic-consistency metrics above.
