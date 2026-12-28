"""Project-specific feature engineering over a pandas DataFrame."""
import numpy as np
import pandas as pd

def engineer_features(frame: pd.DataFrame) -> pd.DataFrame:
    d=frame.copy()
    if d.empty: return d
    d["utilization_index"] = (0.30*d.visits_90d.clip(0,15)/15 + 0.30*d.ed_visits_90d.clip(0,5)/5 + 0.25*d.allowed_cost.clip(0,12000)/12000 + 0.15*d.chronic_conditions.clip(0,7)/7).clip(0,1)
    d["utilization_tier"] = pd.cut(d.utilization_index, [-.001,.35,.65,1], labels=["low","moderate","high"]).astype(str)
    return d
