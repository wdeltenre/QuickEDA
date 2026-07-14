import streamlit as st
import pandas as pd
from shared.components import metric_row


def _info_text(df: pd.DataFrame) -> str:
    idx = df.index
    rows_data = [
        (str(i), col, f"{df[col].count()} non-null", str(df[col].dtype))
        for i, col in enumerate(df.columns)
    ]
    headers = ("#", "Column", "Non-Null Count", "Dtype")
    widths = [
        max(len(headers[j]), max(len(r[j]) for r in rows_data))
        for j in range(4)
    ]

    sep = "  ".join("─" * w for w in widths)
    header_line = "  ".join(h.ljust(w) for h, w in zip(headers, widths))
    col_lines = "\n".join(
        "  ".join(v.ljust(w) for v, w in zip(row, widths))
        for row in rows_data
    )

    mem = df.memory_usage(deep=True).sum()
    mem_str = (
        f"{mem / (1024 ** 2):.1f} MB" if mem >= 1024 ** 2
        else f"{mem / 1024:.1f} KB" if mem >= 1024
        else f"{mem} bytes"
    )

    return "\n".join([
        f"Row index: {idx[0]} → {idx[-1]}  ({len(idx)} entries)",
        "",
        header_line,
        sep,
        col_lines,
        "",
        f"Memory usage: {mem_str}",
    ])


def render(df: pd.DataFrame):
    st.header("Overview")

    metric_row({
        "Rows": f"{df.shape[0]:,}",
        "Columns": df.shape[1],
        "Numeric columns": len(df.select_dtypes(include="number").columns),
        "Categorical columns": len(df.select_dtypes(include="object").columns),
    })

    st.subheader("Sample Rows")
    n = st.slider("Number of rows to sample", 5, 100, 10, key="overview_n")
    st.dataframe(df.sample(min(n, len(df))), use_container_width=True)

    st.subheader("DataFrame Info")
    st.text(_info_text(df))
