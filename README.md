# ✦ InsightForge AI
### Intelligent Business Intelligence · Predictive Analytics · AI-Powered Decision Intelligence

**Turn raw data into business intelligence. Transform insights into action.**

InsightForge AI is an intelligent business intelligence and predictive analytics platform that transforms raw datasets into actionable insights through automated analytics, machine learning, AI-assisted investigations, and interactive visualizations.

Designed to bridge the gap between complex data and business decisions, it brings data exploration, predictive intelligence, anomaly detection, root-cause investigation, and executive reporting into one unified analytical workspace.

<p align="center">
  <strong>Python · Streamlit · Pandas · Scikit-learn · Plotly · SQLite</strong>
</p>

---

## ◈ Platform Overview

InsightForge AI provides an end-to-end analytical environment for exploring datasets, discovering hidden patterns, investigating business performance, and generating data-driven recommendations.

Instead of switching between disconnected analytical tools, users can work through a unified intelligence platform that combines:

- **Descriptive Intelligence** — Understand what happened through automated profiling and interactive analytics.
- **Diagnostic Intelligence** — Investigate why it happened through correlations, segmentation, and root-cause analysis.
- **Predictive Intelligence** — Explore what could happen through forecasting and anomaly detection.
- **Decision Intelligence** — Determine what to do next through AI-assisted recommendations and executive briefings.

## ✦ Core Capabilities

### 01. Data Intelligence & Exploration
- Multi-format dataset ingestion: CSV, TSV, TXT, Excel, JSON, and Parquet.
- Automated data profiling and quality assessment.
- Missing-value, duplicate, and outlier analysis.
- Statistical summaries and exploratory data analysis.
- Interactive dataset exploration.

### 02. AI-Powered Business Analytics
- Natural-language business analytics.
- Automated insight discovery and trend identification.
- Correlation and segment-concentration analysis.
- AI-assisted analytical investigations.
- Context-aware business intelligence.

### 03. Predictive Intelligence
- KPI forecasting using Holt-Winters.
- Forecast uncertainty intervals.
- Trend and performance analysis.
- Predictive business insights.
- Forward-looking decision support.

### 04. Anomaly Detection
- Statistical anomaly detection using Z-score and IQR.
- Unusual pattern identification.
- Outlier investigation.
- Business-impact exploration.

### 05. Root-Cause Intelligence
- Root-cause investigation.
- Correlation-based analysis.
- Business-impact assessment.
- Segment-level performance investigation.
- Evidence-driven analytical insights.

### 06. AI SQL Intelligence
- Natural-language-to-SQL assistance.
- AI-assisted SQL query generation.
- Read-only SQL execution.
- Local in-memory SQLite analytics.
- Query-based dataset exploration.

### 07. Agentic Intelligence
- Conversational BI agent.
- Investigation agent.
- AI-assisted analytical workflows.
- Context-driven business investigations.
- Structured analytical outputs.

### 08. Executive Intelligence & Reporting
- Executive decision briefings.
- Downloadable analytical reports.
- KPI and performance summaries.
- Actionable business recommendations.
- Reusable analytical workflows.

---

## ◈ Analytical Workflow

```text
       DATA INGESTION
             │
             ▼
      DATA PROFILING
             │
             ▼
     QUALITY ASSESSMENT
             │
             ▼
    INTELLIGENCE ENGINE
             │
     ┌───────┼────────┐
     ▼       ▼        ▼
  ANALYTICS FORECASTING ANOMALIES
     │       │        │
     └───────┼────────┘
             ▼
      AI INVESTIGATION
             │
             ▼
       ROOT-CAUSE
        ANALYSIS
             │
             ▼
     EXECUTIVE INSIGHTS
             │
             ▼
    DATA-DRIVEN DECISIONS
```

## ◈ Technology Stack

| Category | Technologies |
|---|---|
| Language | Python |
| Application Framework | Streamlit |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Forecasting | Statsmodels |
| Visualization | Plotly |
| Database | SQLite |
| Data Formats | CSV, TSV, TXT, Excel, JSON, Parquet |
| Interface | Custom CSS, Streamlit Components |

## ◈ Project Structure

```text
insightforge-ai/
│
├── app/
│   ├── main.py
│   │
│   ├── core/
│   │   ├── agent.py
│   │   ├── analytics.py
│   │   ├── anomaly.py
│   │   ├── config.py
│   │   ├── data_loader.py
│   │   ├── forecasting.py
│   │   ├── profiler.py
│   │   ├── reports.py
│   │   ├── root_cause.py
│   │   ├── sql_engine.py
│   │   ├── state.py
│   │   └── workflow.py
│   │
│   ├── ui/
│   │   └── components.py
│   │
│   └── views/
│       ├── agents.py
│       ├── anomalies.py
│       ├── data.py
│       ├── forecasting.py
│       ├── insights.py
│       ├── notebook.py
│       ├── overview.py
│       ├── reports.py
│       ├── root_cause.py
│       ├── sql.py
│       └── workflows.py
│
├── assets/
│   └── styles.css
│
├── data/
│   └── sample_sales_data.csv
│
├── tests/
│   └── test_core.py
│
├── .streamlit/
│   └── config.toml
│
├── requirements.txt
├── .gitignore
└── README.md
```

## ◈ Installation & Setup

### Prerequisites
- Python 3.10 or later.
- Git.
- Visual Studio Code or another Python-compatible editor.

### 1. Clone the repository

```bash
git clone https://github.com/Riyaz077/Insightforge-ai.git
```

### 2. Navigate to the project directory

```bash
cd Insightforge-ai
```

### 3. Create a virtual environment

**Windows PowerShell / CMD:**

```bash
python -m venv .venv
```

### 4. Activate the environment

**Windows CMD:**

```cmd
.venv\Scripts\activate
```

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Launch InsightForge AI

```bash
python -m streamlit run app/main.py
```

### 7. Access the application

Open the local URL displayed in your terminal:

```text
http://localhost:8501
```

**Important:** Always execute the application from the project root directory. The main application entry point is `app/main.py`.

---

## ◈ Security & Data Handling

InsightForge AI incorporates security-conscious analytical execution:

- Uploaded datasets are processed within the active application session.
- SQL operations are restricted to read-only `SELECT` or `WITH` queries.
- SQL analytics operate against a local in-memory SQLite copy of the dataset.
- Sensitive configuration files and environment variables should not be committed to version control.

**Note:** Session processing and read-only SQL restrictions do not independently guarantee complete data privacy. Avoid uploading sensitive datasets to deployments or external AI services unless their data-handling policies have been reviewed.

## ◈ Project Objectives

InsightForge AI aims to make advanced business analytics more accessible by combining traditional analytical techniques with modern AI-assisted intelligence.

Its primary objectives are to:

- Simplify complex data exploration.
- Accelerate business insight discovery.
- Identify hidden patterns and unusual behavior.
- Support predictive and diagnostic analysis.
- Convert analytical findings into actionable decisions.

## ◈ Future Enhancements

Potential directions for further development:

- Advanced multi-agent analytical orchestration.
- Additional forecasting and predictive models.
- Automated business KPI monitoring.
- Advanced scenario and simulation intelligence.
- Enterprise data-source integrations.
- Expanded collaborative reporting capabilities.

## ◈ Author

**Mohamed Riyaz S**

Integrated M.Tech Computer Science & Engineering | Business Analytics

Vellore Institute of Technology, Chennai

- **GitHub:** [@Riyaz077](https://github.com/Riyaz077)
- **LinkedIn:** [Mohamed Riyaz S](https://www.linkedin.com/in/mohamed-riyaz-s07/)

---

<p align="center">
  <strong>INSIGHTFORGE AI</strong><br/>
  <em>From Data to Intelligence. From Intelligence to Impact.</em>
  <br/><br/>
  Designed and Developed by <strong>Mohamed Riyaz S.</strong>
</p>
