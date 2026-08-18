import streamlit as st
import pandas as pd
from shared.charts import histogram, boxplot
from shared.insights import numeric_columns


def render(df: pd.DataFrame):
    st.header("Distributions")

    num_cols = numeric_columns(df)
    if not num_cols:
        st.warning("No numeric columns found.")
        return

    col1, col2 = st.columns([3, 1])
    column = col1.selectbox("Column", num_cols, key="dist_col")
    bins = col2.slider("Bins", 5, 100, 30, key="dist_bins")

    chart_col1, chart_col2 = st.columns(2)
    with chart_col1:
        st.subheader("Histogram")
        histogram(df, column, bins=bins)
    with chart_col2:
        st.subheader("Boxplot")
        boxplot(df, column)

    if st.checkbox("Show all numeric columns", key="dist_all"):
        st.subheader("All Numeric Columns")
        for c in num_cols:
            histogram(df, c, bins=bins)
