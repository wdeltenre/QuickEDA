import streamlit as st
from shared.data_loader import load_csv


def render_uploader():
    st.title("CSV Data Explorer")

    with st.expander("Upload settings", expanded=False):
        col1, col2 = st.columns(2)
        sep = col1.text_input("Delimiter", value=",", max_chars=1, key="upload_sep")
        decimal = col2.text_input("Decimal character", value=".", max_chars=1, key="upload_decimal")

    uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])

    if uploaded_file is not None:
        df = load_csv(uploaded_file, sep=sep, decimal=decimal)
        st.session_state["df"] = df
        st.success(f"Loaded **{df.shape[0]:,} rows × {df.shape[1]} columns**")
    elif "df" not in st.session_state:
        st.info("Upload a CSV file above to get started.")
