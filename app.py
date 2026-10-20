import streamlit as st
from home.uploader import render_uploader
from tabs.overview.view import render as render_overview
from tabs.statistics.view import render as render_statistics
from tabs.missing_values.view import render as render_missing
from tabs.correlations.view import render as render_correlations
from tabs.distributions.view import render as render_distributions
from tabs.duplicates.view import render as render_duplicates
from tabs.assistant.view import render as render_assistant

st.set_page_config(page_title="CSV Explorer", layout="wide")

with st.sidebar:
    st.title("Settings")
    st.session_state["chart_lib"] = st.radio(
        "Chart library",
        ["Plotly", "Matplotlib / Seaborn"],
        index=0,
        key="chart_lib_radio",
    )

render_uploader()

if st.session_state.get("df") is not None:
    df = st.session_state["df"]
    tabs = st.tabs(["Overview", "Statistics", "Missing Values", "Correlations", "Distributions", "Duplicates", "Ask QuickEDA"])
    with tabs[0]:
        render_overview(df)
    with tabs[1]:
        render_statistics(df)
    with tabs[2]:
        render_missing(df)
    with tabs[3]:
        render_correlations(df)
    with tabs[4]:
        render_distributions(df)
    with tabs[5]:
        render_duplicates(df)
    with tabs[6]:
        render_assistant(df)
