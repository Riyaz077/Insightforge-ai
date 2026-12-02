# InsightForge AI

Enterprise-grade AI-powered Business Intelligence and Predictive Analytics platform built with Python and Streamlit.

## Quick start

1. Extract this ZIP file.
2. Open the extracted folder in VS Code.
3. Open a terminal in VS Code.
4. Create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

5. Install dependencies:

```powershell
pip install -r requirements.txt
```

6. Run the application from the project root:

```powershell
streamlit run app/main.py
```

If `streamlit` is not recognized:

```powershell
python -m streamlit run app/main.py
```

Open the local URL shown in the terminal, usually `http://localhost:8501`.

## Features

- CSV, TSV, TXT, Excel, JSON, and Parquet ingestion
- Automated profiling, data-quality scoring, missing values, duplicates, and outliers
- Natural-language business analytics
- AI-assisted read-only SQL generation and execution
- Insight discovery, trends, correlations, and segment concentration
- Anomaly detection using z-score and IQR methods
- KPI forecasting with Holt-Winters and uncertainty intervals
- Root-cause analysis and business-impact investigation
- Conversational BI agent and investigation agent
- Executive decision briefings and downloadable reports
- Reusable analytical workflows
- Premium dark enterprise UI with sidebar navigation

## Important

Always run the app from the project root folder:

```text
D:\projects\insightforge_ai
```

The main Streamlit entry point is:

```text
app/main.py
```

## Security

Uploaded datasets are processed in the active browser session. SQL execution is restricted to read-only SELECT or WITH queries against a local in-memory SQLite copy of the dataset.

Designed and Developed by Mohamed Riyaz S
