import json
import pandas as pd
from shared import insights

TOOLS = [
    {
        "name": "get_shape_summary",
        "description": "Row/column counts and how many columns are numeric vs categorical.",
        "input_schema": {"type": "object", "properties": {}, "required": []},
    },
    {
        "name": "get_dtypes",
        "description": "Per-column non-null count and dtype.",
        "input_schema": {"type": "object", "properties": {}, "required": []},
    },
    {
        "name": "get_describe",
        "description": "Summary statistics: count/mean/std/min/max/quartiles for numeric columns, count/unique/top/freq for categorical columns.",
        "input_schema": {
            "type": "object",
            "properties": {
                "include": {
                    "type": "string",
                    "enum": ["all", "number", "object"],
                    "description": "Which columns to describe. Defaults to all.",
                }
            },
            "required": [],
        },
    },
    {
        "name": "get_unique_counts",
        "description": "Number of unique values per column, sorted descending.",
        "input_schema": {"type": "object", "properties": {}, "required": []},
    },
    {
        "name": "get_value_counts",
        "description": "Most frequent values in a single column, with counts (or proportions).",
        "input_schema": {
            "type": "object",
            "properties": {
                "column": {"type": "string", "description": "Column name"},
                "normalize": {"type": "boolean", "description": "Return proportions instead of raw counts"},
            },
            "required": ["column"],
        },
    },
    {
        "name": "get_missing_summary",
        "description": (
            "Missing value counts and percentages per column, plus totals (total missing, "
            "columns with missing data, completely empty columns). Only detects real NaN/None -- "
            "use get_placeholder_values for disguised missing values like the string 'missing'."
        ),
        "input_schema": {"type": "object", "properties": {}, "required": []},
    },
    {
        "name": "get_correlation",
        "description": "Pearson correlation of every numeric column against one target numeric column, sorted.",
        "input_schema": {
            "type": "object",
            "properties": {
                "target": {"type": "string", "description": "Numeric column to correlate against"},
                "ascending": {"type": "boolean", "description": "Sort ascending instead of descending"},
            },
            "required": ["target"],
        },
    },
    {
        "name": "get_duplicate_count",
        "description": "Number of fully duplicated rows in the dataset.",
        "input_schema": {"type": "object", "properties": {}, "required": []},
    },
    {
        "name": "get_placeholder_values",
        "description": (
            "Scans every text column for values that look like a disguised missing value "
            "(e.g. 'missing', 'none', 'null', 'n/a', 'na', 'unknown', '-', '?', 'nan', 'undefined') "
            "even though pandas would not count them as NaN. Returns counts per column/value."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "keywords": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Override the default keyword list",
                }
            },
            "required": [],
        },
    },
]


def _tool_shape_summary(df, args):
    return insights.shape_summary(df)


def _tool_dtypes(df, args):
    return insights.dtypes_summary(df).to_dict(orient="records")


def _tool_describe(df, args):
    table = insights.describe_table(df, include=args.get("include", "all"))
    return table.reset_index().rename(columns={"index": "stat"}).to_dict(orient="records")


def _tool_unique_counts(df, args):
    return insights.unique_counts(df).reset_index().rename(columns={"index": "column"}).to_dict(orient="records")


def _tool_value_counts(df, args):
    column = args["column"]
    if column not in df.columns:
        return {"error": f"Column '{column}' not found."}
    series = insights.value_counts_for(df, column, normalize=args.get("normalize", False))
    return series.reset_index().rename(columns={"index": column}).to_dict(orient="records")


def _tool_missing_summary(df, args):
    totals = insights.missing_totals(df)
    per_column = insights.missing_summary(df).reset_index().rename(columns={"index": "column"}).to_dict(orient="records")
    return {**totals, "per_column": per_column}


def _tool_correlation(df, args):
    target = args["target"]
    if target not in insights.numeric_columns(df):
        return {"error": f"'{target}' is not a numeric column."}
    series = insights.correlation_with(df, target, ascending=args.get("ascending", False))
    return series.reset_index().rename(columns={"index": "column"}).to_dict(orient="records")


def _tool_duplicate_count(df, args):
    return {"duplicate_count": insights.duplicate_count(df)}


def _tool_placeholder_values(df, args):
    result = insights.placeholder_value_counts(df, keywords=args.get("keywords"))
    return result.to_dict(orient="records")


_DISPATCH = {
    "get_shape_summary": _tool_shape_summary,
    "get_dtypes": _tool_dtypes,
    "get_describe": _tool_describe,
    "get_unique_counts": _tool_unique_counts,
    "get_value_counts": _tool_value_counts,
    "get_missing_summary": _tool_missing_summary,
    "get_correlation": _tool_correlation,
    "get_duplicate_count": _tool_duplicate_count,
    "get_placeholder_values": _tool_placeholder_values,
}


def run_tool(name: str, args: dict, df: pd.DataFrame) -> str:
    handler = _DISPATCH.get(name)
    if handler is None:
        return json.dumps({"error": f"Unknown tool '{name}'"})
    try:
        result = handler(df, args)
    except Exception as e:
        return json.dumps({"error": str(e)})
    return json.dumps(result, default=str)
