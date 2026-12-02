import pandas as pd
from app.core.analytics import detect_date_column, kpis, top_categories
from app.core.anomaly import detect_anomalies, category_anomalies
from app.core.forecasting import forecast_series, prepare_series
from app.core.root_cause import investigate

def answer_question(question, df, profile):
    question = question.lower()
    numeric = profile["numeric"]
    date_column = detect_date_column(df)
    metric = next(
        (column for column in numeric if column in question or column.replace("_", " ") in question),
        numeric[0] if numeric else None,
    )
    dimension = next(
        (column for column in profile["categorical"] if column in question or column.replace("_", " ") in question),
        profile["categorical"][0] if profile["categorical"] else None,
    )
    if not metric:
        return {"answer": "No numeric measure was identified in the dataset.", "evidence": []}
    if any(word in question for word in ["forecast", "predict", "future", "next"]) and date_column:
        result = forecast_series(prepare_series(df, date_column, metric), 30)
        return {
            "answer": f"Forecasted {metric} over the next 30 days is approximately {result['total_forecast']:,.2f}. The expected direction is {result['trend']}.",
            "evidence": ["Forecast generated using Holt-Winters exponential smoothing."],
        }
    if any(word in question for word in ["anomaly", "unusual", "spike", "drop", "issue", "problem"]):
        anomalies = detect_anomalies(df, metric, date_column)
        return {
            "answer": f"Detected {len(anomalies)} potential anomalies in {metric}." if not anomalies.empty else f"No material anomalies were detected in {metric}.",
            "evidence": [anomalies.head(5).to_dict("records")] if not anomalies.empty else ["Z-score and IQR checks found no material deviations."],
        }
    if any(word in question for word in ["why", "cause", "driver", "root", "investigate"]):
        findings = investigate(df, metric, dimension, date_column)
        return {"answer": "The leading contributing factors are identified below.", "evidence": findings}
    if dimension and any(word in question for word in ["top", "best", "worst", "segment", "by", "compare"]):
        ranked = top_categories(df, dimension, metric)
        if ranked.empty:
            return {"answer": "No category data is available.", "evidence": []}
        return {
            "answer": f"{ranked.iloc[0][dimension]} leads {dimension} by total {metric}, with {ranked.iloc[0][metric]:,.2f}.",
            "evidence": [ranked.head(5).to_dict("records")],
        }
    stats = kpis(df, metric)
    return {
        "answer": f"Total {metric} is {stats['total']:,.2f}, with an average of {stats['average']:,.2f} across {stats['records']:,} records.",
        "evidence": [stats],
    }

def investigate_issue(df, profile, metric=None, dimension=None):
    numeric = profile["numeric"]
    metric = metric or (numeric[0] if numeric else None)
    dimension = dimension or (profile["categorical"][0] if profile["categorical"] else None)
    date_column = detect_date_column(df)
    findings = investigate(df, metric, dimension, date_column)
    anomalies = detect_anomalies(df, metric, date_column)
    segment_risks = category_anomalies(df, dimension, metric) if dimension else pd.DataFrame()
    actions = [
        "Validate affected records and confirm whether the deviation reflects a real operational event.",
        "Compare the affected period with the prior comparable period.",
        "Assign an owner to the highest-impact driver and define a corrective action.",
        "Monitor the KPI for the next 7 to 14 periods.",
    ]
    summary = f"Investigation identified {len(findings)} material factors and {len(anomalies)} anomalous observations."
    if not segment_risks.empty:
        summary += f" {len(segment_risks)} segments show meaningful deviation."
    return {"summary": summary, "findings": findings, "anomalies": anomalies, "actions": actions}
