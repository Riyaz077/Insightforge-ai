from datetime import datetime
from app.core.analytics import discover_insights, detect_date_column, trend_analysis
from app.core.anomaly import detect_anomalies

def executive_briefing(df, profile, metric=None):
    numeric = profile["numeric"]
    metric = metric or (numeric[0] if numeric else None)
    date_column = detect_date_column(df)
    trend = trend_analysis(df, date_column, metric) if metric and date_column else None
    anomalies = detect_anomalies(df, metric, date_column) if metric else None
    summary = [
        f"The dataset contains {profile['rows']:,} records across {profile['columns']} fields.",
        f"Data-quality score is {profile['quality_score']}/100.",
    ]
    if metric:
        summary.append(f"{metric} totals {df[metric].sum():,.2f}, averaging {df[metric].mean():,.2f}.")
    if trend:
        summary.append(f"{metric} is {trend['direction']} with a net change of {trend['change']:,.2f}.")
    if anomalies is not None and not anomalies.empty:
        summary.append(f"{len(anomalies)} potential anomalies require review.")
    return {
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "summary": summary,
        "insights": discover_insights(df, profile),
        "recommendations": [
            "Prioritize the highest-impact business segments.",
            "Monitor the primary KPI and anomaly rate weekly.",
            "Use identified correlations to target interventions.",
            "Resolve data-quality issues before executive reporting.",
        ],
    }

def format_report(report):
    lines = ["# Executive Decision Briefing", f"Generated: {report['generated_at']}", "", "## Executive summary"]
    lines += [f"- {item}" for item in report["summary"]]
    lines += ["", "## Key insights"]
    lines += [f"- **{item['title']}** - {item['detail']}" for item in report["insights"]]
    lines += ["", "## Recommendations"]
    lines += [f"- {item}" for item in report["recommendations"]]
    lines += ["", "Designed and Developed by Mohamed Riyaz S"]
    return "\n".join(lines)
