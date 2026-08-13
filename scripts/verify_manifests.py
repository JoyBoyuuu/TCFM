#!/usr/bin/env python3
"""Verify that the published manifests resolve against a LibriSpeech root."""

import argparse
import csv
import hashlib
import json
from pathlib import Path


EXPECTED = {
    "train_4096.csv": 4096,
    "dev_256.csv": 256,
    "test_clean_all_valid.csv": 859,
    "test_other_all_valid.csv": 784,
}

CHECKSUM_KEYS = {
    "train_4096.csv": "selected/train_4096.csv",
    "dev_256.csv": "selected/dev_256.csv",
    "test_clean_all_valid.csv": "selected/test_clean_all_valid.csv",
    "test_other_all_valid.csv": "selected/test_other_all_valid.csv",
}


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest-dir", default="data/manifests")
    parser.add_argument("--audio-root", required=True, help="Directory containing split folders")
    args = parser.parse_args()
    manifest_dir = Path(args.manifest_dir)
    audio_root = Path(args.audio_root)
    with (manifest_dir / "manifest_checksums.json").open() as handle:
        checksums = json.load(handle)
    failures = []
    for name, expected in EXPECTED.items():
        path = manifest_dir / name
        with path.open(newline="") as handle:
            rows = list(csv.DictReader(handle))
        missing = [row["path"] for row in rows if not (audio_root / row["path"]).is_file()]
        digest = sha256(path)
        expected_digest = checksums[CHECKSUM_KEYS[name]]
        checksum_ok = digest == expected_digest
        print(
            f"{name}: rows={len(rows)} sha256={digest} "
            f"checksum_ok={checksum_ok} missing={len(missing)}"
        )
        if len(rows) != expected or missing or not checksum_ok:
            failures.append(name)
    if failures:
        raise SystemExit(f"manifest verification failed: {', '.join(failures)}")


if __name__ == "__main__":
    main()
