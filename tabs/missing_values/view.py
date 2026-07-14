import streamlit as st
import pandas as pd
from shared.components import metric_row
from shared.charts import missing_heatmap


def render(df: pd.DataFrame):
    st.header("Missing Values")

    missing_count = df.isnull().sum()
    missing_pct = (df.isnull().mean() * 100).round(2)

    metric_row({
        "Total missing values": f"{missing_count.sum():,}",
        "Columns with missing data": int((missing_count > 0).sum()),
        "Completely empty columns": int((missing_count == len(df)).sum()),
    })

    st.subheader("Missing Value Summary")
    summary = pd.DataFrame({
        "Missing count": missing_count,
        "Missing %": missing_pct,
    }).sort_values("Missing count", ascending=False)

    show_all = st.checkbox("Show all columns (including complete ones)", key="mv_show_all")
    st.dataframe(summary if show_all else summary[summary["Missing count"] > 0], use_container_width=True)

    if missing_count.sum() > 0:
        st.subheader("Missing Value Heatmap")
        missing_heatmap(df)
    else:
        st.success("No missing values found in this dataset.")
