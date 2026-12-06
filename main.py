"""Small reproducible portfolio project using synthetic, non-sensitive data."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
def sample_data(seed=42):
    rng = np.random.default_rng(seed)
    return pd.DataFrame({"week": np.tile(np.arange(1, 13), 10), "cases": rng.poisson(18, 120), "risk": rng.uniform(0, 1, 120), "group": np.repeat([f"Group {i}" for i in range(10)], 12)})

def run():
    import streamlit as st
    import plotly.express as px
    st.title("Healthcare Utilization Dashboard")
    df = sample_data()
    group = st.selectbox("Select group", sorted(df.group.unique()))
    filtered = df[df.group == group]
    st.metric("Total cases", int(filtered.cases.sum()))
    st.plotly_chart(px.line(filtered, x="week", y="cases", title="Weekly cases"), use_container_width=True)
    st.dataframe(filtered)

if __name__ == "__main__":
    run()
