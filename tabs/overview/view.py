import streamlit as st
import pandas as pd
from shared.components import metric_row
from shared.insights import shape_summary, dtypes_summary, memory_usage_bytes


def _info_text(df: pd.DataFrame) -> str:
    idx = df.index
    dtypes_df = dtypes_summary(df)
    rows_data = [
        (str(i), row["column"], f"{row['non_null_count']} non-null", row["dtype"])
        for i, row in dtypes_df.iterrows()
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

    mem = memory_usage_bytes(df)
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

    summary = shape_summary(df)
    metric_row({
        "Rows": f"{summary['rows']:,}",
        "Columns": summary["columns"],
        "Numeric columns": summary["numeric_columns"],
        "Categorical columns": summary["categorical_columns"],
    })

    st.subheader("Sample Rows")
    n = st.slider("Number of rows to sample", 5, 100, 10, key="overview_n")
    st.dataframe(df.sample(min(n, len(df))), use_container_width=True)

    st.subheader("DataFrame Info")
    st.text(_info_text(df))
