import streamlit as st
import pandas as pd


def metric_row(metrics: dict):
    cols = st.columns(len(metrics))
    for col, (label, value) in zip(cols, metrics.items()):
        col.metric(label, value)


def column_selector(df: pd.DataFrame, label: str, key: str, numeric_only: bool = False) -> str:
    cols = df.select_dtypes(include="number").columns.tolist() if numeric_only else df.columns.tolist()
    return st.selectbox(label, cols, key=key)
