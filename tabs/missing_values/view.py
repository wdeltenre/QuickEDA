import streamlit as st
import pandas as pd
from shared.components import metric_row
from shared.charts import missing_heatmap
from shared.insights import missing_summary, missing_totals


def render(df: pd.DataFrame):
    st.header("Missing Values")

    totals = missing_totals(df)

    metric_row({
        "Total missing values": f"{totals['total_missing']:,}",
        "Columns with missing data": totals["columns_with_missing"],
        "Completely empty columns": totals["completely_empty_columns"],
    })

    st.subheader("Missing Value Summary")
    summary = missing_summary(df)

    show_all = st.checkbox("Show all columns (including complete ones)", key="mv_show_all")
    st.dataframe(summary if show_all else summary[summary["Missing count"] > 0], use_container_width=True)

    if totals["total_missing"] > 0:
        st.subheader("Missing Value Heatmap")
        missing_heatmap(df)
    else:
        st.success("No missing values found in this dataset.")
