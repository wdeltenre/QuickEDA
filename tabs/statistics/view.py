import streamlit as st
import pandas as pd
from shared.insights import describe_table, unique_counts, value_counts_for


def render(df: pd.DataFrame):
    st.header("Statistics")

    st.subheader("Describe")
    include = st.radio(
        "Include dtypes", ["all", "numeric only", "categorical only"],
        horizontal=True, key="stats_include"
    )
    inc_map = {"all": "all", "numeric only": "number", "categorical only": "object"}
    st.dataframe(describe_table(df, include=inc_map[include]), use_container_width=True)

    st.subheader("Unique Values per Column")
    st.dataframe(unique_counts(df), use_container_width=True)

    st.subheader("Value Counts")
    col = st.selectbox("Select column", df.columns, key="stats_col")
    normalize = st.checkbox("Show as proportions", key="stats_normalize")
    max_rows = st.slider("Max rows to show", 5, 100, 20, key="stats_max_rows")
    st.dataframe(
        value_counts_for(df, col, normalize=normalize).head(max_rows),
        use_container_width=True,
    )
