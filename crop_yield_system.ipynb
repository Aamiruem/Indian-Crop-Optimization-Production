from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.config import METADATA_PATH, MODEL_PATH, PROCESSED_DATA_PATH, RAW_DATA_PATH  # noqa: E402
from src.data_generation import write_demo_data  # noqa: E402
from src.modeling import train_and_save  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate data and train all project artifacts.")
    parser.add_argument("--force", action="store_true", help="Regenerate data and retrain even when artifacts exist.")
    parser.add_argument("--fast", action="store_true", help="Use fewer trees for a quick smoke run.")
    parser.add_argument("--rows", type=int, default=12_000, help="Number of clean base rows before quality issues are injected.")
    args = parser.parse_args()

    if args.force or not RAW_DATA_PATH.exists():
        raw = write_demo_data(rows=args.rows)
        print(f"1/2 Generated {len(raw):,} raw records")
    else:
        raw = pd.read_csv(RAW_DATA_PATH)
        print(f"1/2 Reused {len(raw):,} raw records")

    required = [PROCESSED_DATA_PATH, MODEL_PATH, METADATA_PATH]
    if args.force or not all(path.exists() for path in required):
        metadata = train_and_save(raw, fast=args.fast)
        print(f"2/2 Trained {metadata['best_model']} with test R² {metadata['metrics']['R2']:.4f}")
    else:
        print("2/2 Existing trained artifacts are ready")


if __name__ == "__main__":
    main()
