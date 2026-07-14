import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px


def _lib() -> str:
    return st.session_state.get("chart_lib", "Plotly")


def heatmap(data: pd.DataFrame, title: str = "Heatmap"):
    if _lib() == "Plotly":
        fig = px.imshow(data, text_auto=".2f", color_continuous_scale="RdBu_r", title=title)
        st.plotly_chart(fig, use_container_width=True)
    else:
        fig, ax = plt.subplots(figsize=(10, 8))
        sns.heatmap(data, annot=True, fmt=".2f", cmap="coolwarm", ax=ax)
        ax.set_title(title)
        st.pyplot(fig)
        plt.close(fig)


def histogram(df: pd.DataFrame, column: str, bins: int = 30):
    if _lib() == "Plotly":
        fig = px.histogram(df, x=column, nbins=bins, title=f"Distribution of {column}")
        st.plotly_chart(fig, use_container_width=True)
    else:
        fig, ax = plt.subplots()
        ax.hist(df[column].dropna(), bins=bins, edgecolor="white")
        ax.set_title(f"Distribution of {column}")
        ax.set_xlabel(column)
        st.pyplot(fig)
        plt.close(fig)


def boxplot(df: pd.DataFrame, column: str):
    if _lib() == "Plotly":
        fig = px.box(df, y=column, title=f"Boxplot of {column}")
        st.plotly_chart(fig, use_container_width=True)
    else:
        fig, ax = plt.subplots()
        sns.boxplot(y=df[column].dropna(), ax=ax)
        ax.set_title(f"Boxplot of {column}")
        st.pyplot(fig)
        plt.close(fig)


def missing_heatmap(df: pd.DataFrame):
    if _lib() == "Plotly":
        fig = px.imshow(
            df.isnull().astype(int).T,
            color_continuous_scale=["white", "purple"],
            title="Missing Value Heatmap",
            labels={"color": "Missing"},
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        fig, ax = plt.subplots(figsize=(12, 6))
        sns.heatmap(df.isnull(), cbar=False, cmap="viridis", ax=ax)
        ax.set_title("Missing Value Heatmap")
        st.pyplot(fig)
        plt.close(fig)
