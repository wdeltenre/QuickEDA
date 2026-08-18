import streamlit as st
import pandas as pd
from shared.insights import duplicate_count as _duplicate_count, duplicated_rows


def render(df: pd.DataFrame):
    st.header("Duplicates")

    dup_count = _duplicate_count(df)
    st.metric("Duplicated rows", f"{dup_count:,}")

    if dup_count > 0:
        subset = st.multiselect(
            "Check duplicates on specific columns (empty = all columns)",
            df.columns.tolist(),
            key="dup_subset",
        )
        keep = st.radio("Keep", ["first", "last", False], key="dup_keep", horizontal=True)
        dup_rows = duplicated_rows(df, subset=subset or None, keep=keep)

        st.caption(f"{len(dup_rows):,} rows flagged as duplicates with current settings.")
        if st.checkbox("Show duplicated rows", key="dup_show"):
            st.dataframe(dup_rows, use_container_width=True)
    else:
        st.success("No duplicated rows found.")
