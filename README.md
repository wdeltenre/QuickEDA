# QuickEDA

A Streamlit app that automates the repetitive first step of any data science project — exploratory data analysis. Upload a CSV, get instant insights instead of re-writing the same pandas cells for every new dataset.

## Overview

QuickEDA was built to speed up the EDA phase of the [digit_recognizer](https://github.com/wdeltenre/digit-recognizer), [titanic](https://github.com/wdeltenre/titanic) and [pump-it-up](https://github.com/wdeltenre/pump-it-up) projects, and is now a standalone tool for exploring any CSV file.

![QuickEDA demo](images/demo.gif)

## Features

Upload a CSV (configurable delimiter and decimal character) and explore it across six tabs:

- **Overview** — shape, column types, quick preview
- **Statistics** — summary statistics per column
- **Missing Values** — missing value counts and patterns
- **Correlations** — correlation matrix between numeric features
- **Distributions** — per-column distribution plots
- **Duplicates** — duplicate row detection

Charts can be rendered with either **Plotly** or **Matplotlib / Seaborn**, switchable from the sidebar.

## Tech stack

- Python, Streamlit
- pandas
- Plotly, matplotlib, seaborn

## Project structure

```
QuickEDA/
├── app.py                    # entry point, tab layout, sidebar settings
├── home/
│   └── uploader.py           # CSV upload + parsing
├── shared/
│   ├── data_loader.py        # CSV loading logic
│   ├── charts.py             # shared chart helpers
│   └── components.py         # shared UI components
├── tabs/
│   ├── overview/
│   ├── statistics/
│   ├── missing_values/
│   ├── correlations/
│   ├── distributions/
│   └── duplicates/           # one view.py per tab
└── requirements.txt
```

## Getting started

```bash
git clone https://github.com/wdeltenre/QuickEDA.git
cd QuickEDA
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Then open the local URL Streamlit prints (typically `http://localhost:8501`) and upload a CSV to get started.
