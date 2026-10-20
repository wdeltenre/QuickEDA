import pandas as pd
import streamlit as st


def numeric_columns(df: pd.DataFrame) -> list:
    return df.select_dtypes(include="number").columns.tolist()


def categorical_columns(df: pd.DataFrame) -> list:
    return df.select_dtypes(include="object").columns.tolist()


def shape_summary(df: pd.DataFrame) -> dict:
    return {
        "rows": df.shape[0],
        "columns": df.shape[1],
        "numeric_columns": len(numeric_columns(df)),
        "categorical_columns": len(categorical_columns(df)),
    }


def dtypes_summary(df: pd.DataFrame) -> pd.DataFrame:
    return pd.DataFrame({
        "column": df.columns,
        "non_null_count": [df[col].count() for col in df.columns],
        "dtype": [str(df[col].dtype) for col in df.columns],
    })


def memory_usage_bytes(df: pd.DataFrame) -> int:
    return int(df.memory_usage(deep=True).sum())


@st.cache_data
def describe_table(df: pd.DataFrame, include="all") -> pd.DataFrame:
    return df.describe(include=include)


def unique_counts(df: pd.DataFrame) -> pd.Series:
    return df.nunique().rename("unique_count").sort_values(ascending=False)


def value_counts_for(df: pd.DataFrame, column: str, normalize: bool = False) -> pd.Series:
    return df[column].value_counts(normalize=normalize).rename("count")


def missing_counts(df: pd.DataFrame) -> pd.Series:
    return df.isnull().sum()


def missing_percentages(df: pd.DataFrame) -> pd.Series:
    return (df.isnull().mean() * 100).round(2)


def missing_summary(df: pd.DataFrame) -> pd.DataFrame:
    return pd.DataFrame({
        "Missing count": missing_counts(df),
        "Missing %": missing_percentages(df),
    }).sort_values("Missing count", ascending=False)


def missing_totals(df: pd.DataFrame) -> dict:
    counts = missing_counts(df)
    return {
        "total_missing": int(counts.sum()),
        "columns_with_missing": int((counts > 0).sum()),
        "completely_empty_columns": int((counts == len(df)).sum()),
    }


@st.cache_data
def correlation_matrix(df: pd.DataFrame) -> pd.DataFrame:
    return df.corr(numeric_only=True)


def correlation_with(df: pd.DataFrame, target: str, ascending: bool = False) -> pd.Series:
    return correlation_matrix(df)[target].sort_values(ascending=ascending)


DEFAULT_PLACEHOLDER_KEYWORDS = {
    "missing", "none", "null", "n/a", "na", "unknown", "-", "?", "nan", "undefined",
}


@st.cache_data
def placeholder_value_counts(df: pd.DataFrame, keywords=None) -> pd.DataFrame:
    keyword_set = {k.strip().lower() for k in (keywords or DEFAULT_PLACEHOLDER_KEYWORDS)}
    rows = []
    for col in df.select_dtypes(include="object").columns:
        normalized = df[col].dropna().astype(str).str.strip().str.lower()
        matches = normalized[normalized.isin(keyword_set)]
        for value, count in matches.value_counts().items():
            rows.append({"column": col, "value": value, "count": int(count)})
    return pd.DataFrame(rows, columns=["column", "value", "count"])


@st.cache_data
def duplicate_count(df: pd.DataFrame) -> int:
    return int(df.duplicated().sum())


@st.cache_data
def duplicated_rows(df: pd.DataFrame, subset=None, keep="first") -> pd.DataFrame:
    return df[df.duplicated(subset=subset, keep=keep)]
