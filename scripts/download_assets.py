#!/usr/bin/env python3
"""Download the public Flow-SLM checkpoint and warm reusable model caches."""

import argparse
import os
from pathlib import Path


FLOW_SLM_1B_EXTENDED_ID = "1YKiv-BD5r3MoCUZemHSWbZFv_diE2AbH"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--checkpoint-dir", default="checkpoints")
    parser.add_argument("--cache-dir", default="cache/huggingface")
    parser.add_argument("--skip-flow-slm", action="store_true")
    parser.add_argument("--with-evaluation", action="store_true")
    args = parser.parse_args()

    checkpoint_dir = Path(args.checkpoint_dir)
    cache_dir = Path(args.cache_dir)
    checkpoint_dir.mkdir(parents=True, exist_ok=True)
    cache_dir.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("HF_HOME", str(cache_dir.resolve()))

    if not args.skip_flow_slm:
        import gdown

        output = checkpoint_dir / "flow_slm_1b_extended.bin"
        if not output.is_file():
            gdown.download(id=FLOW_SLM_1B_EXTENDED_ID, output=str(output), quiet=False)
        print(f"Flow-SLM checkpoint: {output}")

    from transformers import AutoFeatureExtractor, AutoModelForCausalLM, MimiModel

    MimiModel.from_pretrained("kyutai/mimi")
    AutoModelForCausalLM.from_pretrained("apple/OpenELM-1_1B", trust_remote_code=True)
    if args.with_evaluation:
        from transformers import WavLMForXVector

        AutoFeatureExtractor.from_pretrained("microsoft/wavlm-base-plus-sv")
        WavLMForXVector.from_pretrained("microsoft/wavlm-base-plus-sv")
        AutoModelForCausalLM.from_pretrained("gpt2")
        import torchaudio

        torchaudio.pipelines.WAVLM_BASE.get_model()
    print(f"Hugging Face cache: {cache_dir}")


if __name__ == "__main__":
    main()
