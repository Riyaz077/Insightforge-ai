import numpy as np
import pandas as pd

def detect_date_column(df):
    dates = df.select_dtypes(include=["datetime", "datetimetz"]).columns
    return dates[0] if len(dates) else None

def kpis(df, metric=None):
    numeric = df.select_dtypes(include=[np.number]).columns
    metric = metric or (numeric[0] if len(numeric) else None)
    if not metric:
        return {}
    values = pd.to_numeric(df[metric], errors="coerce").dropna()
    if values.empty:
        return {}
    return {
        "metric": metric,
        "total": float(values.sum()),
        "average": float(values.mean()),
        "records": int(len(values)),
    }

def top_categories(df, dimension, metric, limit=10):
    if dimension not in df or metric not in df:
        return pd.DataFrame()
    return df.groupby(dimension, dropna=False)[metric].sum().sort_values(ascending=False).head(limit).reset_index()

def correlations(df, target, threshold=0.3):
    numeric = df.select_dtypes(include=[np.number])
    if target not in numeric or len(numeric.columns) < 2:
        return pd.DataFrame(columns=["feature", "correlation"])
    correlation = numeric.corr()[target].drop(target).dropna().sort_values(key=abs, ascending=False)
    correlation = correlation[abs(correlation) >= threshold]
    return correlation.reset_index().rename(columns={"index": "feature", target: "correlation"})

def trend_analysis(df, date_column, metric):
    if not date_column or metric not in df:
        return None
    series = df.groupby(pd.Grouper(key=date_column, freq="D"))[metric].sum().dropna()
    if len(series) < 3:
        return None
    slope = float(np.polyfit(np.arange(len(series)), series.values, 1)[0])
    change = float(series.iloc[-1] - series.iloc[0])
    percentage = change / abs(series.iloc[0]) * 100 if series.iloc[0] else 0
    direction = "increasing" if slope > 0 else "decreasing" if slope < 0 else "stable"
    return {"series": series, "slope": slope, "change": change, "pct_change": percentage, "direction": direction}

def discover_insights(df, profile):
    insights = []
    numeric = profile["numeric"]
    date_column = detect_date_column(df)
    for metric in numeric[:3]:
        trend = trend_analysis(df, date_column, metric) if date_column else None
        if trend:
            insights.append({
                "type": "Trend",
                "title": f"{metric} is {trend['direction']}",
                "detail": f"Net change across the period is {trend['change']:,.2f} ({trend['pct_change']:.1f}%).",
                "confidence": "Medium",
            })
    if numeric:
        for dimension in profile["categorical"][:3]:
            ranked = top_categories(df, dimension, numeric[0], 3)
            if not ranked.empty:
                top = ranked.iloc[0]
                share = top[numeric[0]] / max(df[numeric[0]].sum(), 1e-9) * 100
                insights.append({
                    "type": "Concentration",
                    "title": f"{top[dimension]} leads {numeric[0]}",
                    "detail": f"It contributes {share:.1f}% of total {numeric[0]}.",
                    "confidence": "High",
                })
    if not insights:
        insights.append({
            "type": "Profile",
            "title": "Dataset ready for analysis",
            "detail": f"The dataset contains {profile['rows']:,} rows and {profile['columns']} columns.",
            "confidence": "High",
        })
    return insights
