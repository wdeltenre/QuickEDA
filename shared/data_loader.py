import pandas as pd
import streamlit as st


@st.cache_data
def load_csv(file, sep: str = ",", decimal: str = ".") -> pd.DataFrame:
    return pd.read_csv(file, sep=sep, decimal=decimal)
