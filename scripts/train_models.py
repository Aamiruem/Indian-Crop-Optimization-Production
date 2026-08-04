from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.config import RAW_DATA_PATH  # noqa: E402
from src.data_generation import write_demo_data  # noqa: E402
from src.modeling import train_and_save  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser(description="Retrain and compare crop-yield regression models.")
    parser.add_argument("--fast", action="store_true")
    args = parser.parse_args()
    raw = pd.read_csv(RAW_DATA_PATH) if RAW_DATA_PATH.exists() else write_demo_data()
    metadata = train_and_save(raw, fast=args.fast)
    print("Training complete")
    print(f"Best model: {metadata['best_model']}")
    for name, value in metadata["metrics"].items():
        print(f"{name}: {value}")


if __name__ == "__main__":
    main()
