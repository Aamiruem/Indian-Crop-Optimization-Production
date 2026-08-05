from __future__ import annotations

import pandas as pd

from src.config import ROTATION_GUIDE_PATH


def recommend_rotation(previous_crop: str, next_season: str, soil_type: str, top_n: int = 3) -> pd.DataFrame:
    guide = pd.read_csv(ROTATION_GUIDE_PATH)
    candidates = guide[guide["previous_crop"].eq(previous_crop)].copy()
    # Add lower-confidence generic fallbacks so the interface can always return
    # three distinct options while preserving exact matched rotations first.
    if len(candidates["recommended_crop"].unique()) < top_n:
        existing = set(candidates["recommended_crop"])
        fallback = guide[
            ~guide["recommended_crop"].isin(existing | {previous_crop})
        ].copy()
        fallback["previous_crop"] = previous_crop
        fallback["base_score"] = fallback["base_score"] - 18
        fallback["reason"] = "General fallback: " + fallback["reason"].str.lower()
        candidates = pd.concat([candidates, fallback], ignore_index=True)
    candidates["season_match"] = candidates["next_season"].eq(next_season).astype(int)
    candidates["soil_match"] = candidates["preferred_soil"].eq(soil_type).astype(int)
    candidates["rotation_score"] = (
        candidates["base_score"] + 6 * candidates["season_match"] + 4 * candidates["soil_match"]
    ).clip(upper=100)
    return (
        candidates.sort_values(["rotation_score", "season_match", "soil_match"], ascending=False)
        .drop_duplicates("recommended_crop")
        .head(top_n)
        .reset_index(drop=True)
    )
