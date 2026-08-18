import streamlit as st
import pandas as pd
from shared.charts import heatmap
from shared.insights import numeric_columns, correlation_matrix


def render(df: pd.DataFrame):
    st.header("Correlations")
    st.caption("Pearson correlation only captures linear relationships.")

    num_cols = numeric_columns(df)
    if len(num_cols) < 2:
        st.warning("Need at least 2 numeric columns for correlation analysis.")
        return

    corr_matrix = correlation_matrix(df)

    st.subheader("Sorted Correlation")
    col1, col2 = st.columns([3, 1])
    target = col1.selectbox("Target column", num_cols, key="corr_target")
    ascending = col2.checkbox("Ascending", value=False, key="corr_asc")

    st.dataframe(
        corr_matrix[target]
        .sort_values(ascending=ascending)
        .rename(f"Correlation with '{target}'"),
        use_container_width=True,
    )

    st.subheader("Correlation Heatmap")
    heatmap(corr_matrix, title="Correlation Matrix")
