# TCFM final experiment analysis

Date: 2026-07-30 (Asia/Taipei)

## Completion and integrity

- Slurm job `219356` finished `COMPLETED` with exit code `0:0` after 13:46:30.
- All 16 decoded campaign markers are present.
- Main array stages completed 1,000/1,000 tasks each; full array stages
  completed 600/600 tasks each. No task has a final failed status.
- All 24 formal fine-tunes (8 variants x 3 seeds) are marked completed at
  2,000 steps, and all 24 best-validation checkpoints exist.
- Full decoded aggregation contains 123,225 rows per protocol (4,929 Base
  samples plus 4,929 samples for each of 24 fine-tuned runs).
- Official semantic evaluation contains all 1,600 SALMon pairs, 40,000
  sWUGGY-test pairs and 63,000 sBLIMP-test pairs per evaluated semantic model.

The Slurm stderr contains placement warnings about `--ntasks-per-node` and
`-mpack`, not application failures. Completion records prove that all 32
workers collectively finished every task.

## Direct answer

Yes: **all requested fine-tuning finished**. The modest result is not caused by
missing training. It reflects the actual outcome of the experiment and the
best-checkpoint rule.

Best validation occurred at:

- step 100 for all six CFM/TCFM full-FlowHead runs;
- steps 400/500/600 for all 15 Transformer-unfreezing runs;
- steps 1,800/1,900/2,000 for the three TCFM adapter runs.

Thus every run reached step 2,000, but 21/24 selected checkpoints came from an
earlier step because later validation did not improve. This is strong evidence
that simply training the larger variants longer is not the missing ingredient.

## Primary decoded results

Effects below are candidate minus Base, pooled over matched prompts and all
three training seeds. Brackets are hierarchical 95% bootstrap confidence
intervals. Lower is better for collapse, premature termination, GenPPL and
calibrated boundary distance; higher is better for speaker similarity and a
less-negative speaker drift.

### Open-ended continuation

| Outcome | Base | Best illustrative variant | Variant | Effect vs Base (95% CI) |
| --- | ---: | ---: | --- | ---: |
| Generation collapse | 3.408% | 1.555% | TCFM last-2 | -1.853 pp [-2.347, -1.359] |
| Premature termination | 17.367% | 13.208% | TCFM full Transformer | -4.159 pp [-5.735, -2.522] |
| Speaker similarity | 0.909415 | 0.912781 | TCFM adapter | +0.003367 [+0.002298, +0.004455] |
| Speaker final-minus-initial | -0.05053 | -0.03540 | TCFM last-1 | +0.01514 [+0.00850, +0.02154] |
| Transcript GenPPL | 1,689.98 | 1,012.81 | TCFM full Transformer | -672.70 [-1,174.13, -235.17] |
| 200-ms log-mel distance to natural | 8.5462 | 8.4945 | TCFM adapter | -0.05175 [-0.07862, -0.02511] |

The central positive result is robust: every fine-tuned variant reduced
collapse and premature termination. Transformer variants produced the largest
reductions, while the adapter gave the most consistent speaker and boundary
benefits.

Distributional diagnostics (means over splits and seeds; no hierarchical CI
was produced for FSD) agree with this trend:

- WavLM FSD: Base 3.653; best TCFM last-1 2.888 (about 21% lower).
- emotion2vec FSD: Base 11.372; best TCFM last-2 8.730 (about 23% lower).
- TCFM adapter WavLM FSD is 2.919 (about 20% lower) with only 488,448 trainable
  parameters.

There is a trade-off in open-ended ASR diagnostics. Against the one recorded
LibriSpeech suffix, most TCFM variants increased substitutions and insertions
while decreasing deletions. For example, last-2 changed WER by +2.02 pp, with
+2.98 pp substitutions, -3.04 pp deletions and +2.07 pp insertions. Per the
pre-registered evaluation rule, this is **not a general intelligibility WER**:
open-ended speech can be plausible without matching the recorded future. It is
still useful evidence that the models alter lexical continuation behavior and
should not be described as uniformly better.

Boundary improvement is also not universal. The adapter improved the
natural-calibrated log-mel boundary measure, whereas last-2 slightly worsened
the calibrated WavLM boundary distance (+0.00165, CI [+0.00019, +0.00317]).

### Oracle-semantic acoustic realization

This is the controlled protocol in which all systems receive the same known
future semantic tokens; WER/CER and Mimi q0 agreement are interpretable here.

| Outcome | Base | Best illustrative variant | Variant | Effect vs Base (95% CI) |
| --- | ---: | ---: | --- | ---: |
| Generation collapse | 1.461% | 0.724% | TCFM last-1 | -0.737 pp [-0.920, -0.554] |
| Premature termination | 1.684% | 1.265% | TCFM full Transformer | -0.419 pp [-0.649, -0.223] |
| Speaker similarity | 0.922003 | 0.923280 | TCFM adapter | +0.001277 [+0.000762, +0.001758] |
| Mimi q0 frame agreement | 0.65553 | 0.66977 | TCFM adapter | +0.01424 [+0.01265, +0.01576] |
| Mimi q0 DTW agreement | 0.65646 | 0.67062 | TCFM adapter | +0.01416 [+0.01263, +0.01564] |
| Oracle WER | 28.702% | 28.156% | TCFM adapter | -0.546 pp [-1.783, +0.541] (not significant) |
| Oracle CER | 21.365% | 21.550% | TCFM adapter | +0.185 pp [-0.441, +0.905] (not significant) |

The adapter is the only variant with a clear simultaneous gain in q0
realization, speaker similarity, collapse and WavLM distribution match. Its
oracle WER/CER are statistically indistinguishable from Base. Oracle WavLM FSD
is 0.533 versus Base 0.590 (about 9.8% lower).

The Transformer variants reduce collapse more, but their q0-agreement gains
are not significant across training seeds. Some also have significantly worse
oracle CER: full-FlowHead +1.28 pp, last-1 +1.01 pp, last-2 CE-only +1.47 pp,
and last-4 +1.01 pp. CFM/TCFM full-FlowHead variants reduce semantic q0
agreement and have worse oracle WavLM FSD, so they are not attractive final
models despite their much larger parameter count.

## Semantic preservation

### SALMon

- Base macro accuracy: 65.3125%.
- Best mean: TCFM full Transformer 65.7917%, a small +0.4792 percentage-point
  gain averaged over three seeds.
- Best single run: TCFM last-4 seed 1234 at 65.875%.

The gain is small but broadly consistent among Transformer variants. It should
be reported as a modest preservation/improvement signal, not a major semantic
advance.

### ZeroSpeech sLM21

- Base: sWUGGY test 66.0200%; sBLIMP test 57.1667%.
- Transformer variants: sWUGGY test about 65.868%-65.891%; sBLIMP test about
  56.998%-57.023%.

No Transformer variant improves lexical or syntactic discrimination; they
regress by roughly 0.13-0.15 pp on sWUGGY and 0.14-0.17 pp on sBLIMP.

FlowHead-only systems and the adapter exactly share Base semantic benchmark
scores after semantic-parameter hash verification. That is expected because
these variants leave the scored Transformer semantic path unchanged.

## Model choice and scientific conclusion

The experiment does **not** support the broad claim that more trainable
capacity monotonically improves TCFM. It supports a narrower, useful result:

> TCFM objectives improve continuation stability and the distributional match
> of decoded speech, but gains in semantic modeling and controlled text
> realization are limited and can trade off against lexical fidelity.

Recommended model choices:

1. **TCFM adapter** is the strongest overall choice. It trains only 488,448
   parameters (0.0368% of the 1.328B model), gives the clearest controlled q0
   realization and speaker improvements, improves FSD and boundary log-mel,
   and preserves the semantic Transformer exactly.
2. **TCFM last-2** is the choice if open-ended collapse is the primary target,
   but it carries a small WavLM boundary regression and no ZeroSpeech gain.
3. **TCFM full Transformer** gives the best GenPPL and premature-termination
   reduction, but its 88.9% trainable capacity is difficult to justify against
   the adapter's cleaner controlled result.
4. **Full FlowHead variants** are not recommended: roughly 149.5M trainable
   parameters yield weak speaker/boundary gains and worse controlled semantic
   realization than the 0.49M-parameter adapter.

## Recommended next experiment

- Use adapter as the primary system and last-2 as the high-capacity comparator.
- Early-stop FlowHead runs near step 100 and Transformer runs near steps
  400-600; do not spend 2,000 steps unless validation improves.
- Select checkpoints using a multi-objective validation criterion that includes
  q0 agreement, speaker drift and collapse, rather than training `valid_total`
  alone.
- Add a loss or constraint targeting substitution/insertion behavior in the
  controlled protocol.
- Run blinded human listening/MOS on the matched audio package before making a
  perceptual-naturalness claim.
- Replicate the adapter result with additional training seeds if the final
  paper requires a strong inferential claim; only three training seeds were
  used here.

## Statistical cautions

- Hierarchical intervals cover matched prompts and three training seeds, but
  only three seeds limit between-run inference.
- Hundreds of metrics were explored and the supplied intervals are not
  corrected for multiple comparisons. Primary claims above use the metrics
  specified in `EVALUATION.md`; isolated secondary significant metrics should
  be treated as exploratory.
- FSD tables do not include hierarchical confidence intervals.
- Open-ended WER/CER compare against one valid recorded future and are not
  general intelligibility measures.
