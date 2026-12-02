import numpy as np
import pandas as pd

def detect_anomalies(df, metric, date_column=None, sensitivity=3.0):
    if metric not in df:
        return pd.DataFrame()
    columns = [metric] + ([date_column] if date_column else [])
    work = df[columns].copy()
    work[metric] = pd.to_numeric(work[metric], errors="coerce")
    work = work.dropna(subset=[metric])
    if date_column:
        work = work.groupby(date_column, as_index=False)[metric].sum().sort_values(date_column)
    values = work[metric]
    mean = values.mean()
    std = values.std() or 1e-9
    z_score = (values - mean) / std
    q1, q3 = values.quantile([0.25, 0.75])
    iqr = q3 - q1
    work["z_score"] = z_score.round(2)
    work["anomaly"] = (abs(z_score) >= sensitivity) | ((values < q1 - 1.5 * iqr) | (values > q3 + 1.5 * iqr))
    work["severity"] = np.where(abs(z_score) >= sensitivity * 1.5, "Critical", np.where(work["anomaly"], "High", "Normal"))
    return work[work["anomaly"]].sort_values("z_score", key=abs, ascending=False)

def category_anomalies(df, dimension, metric):
    if dimension not in df or metric not in df:
        return pd.DataFrame()
    grouped = df.groupby(dimension, dropna=False)[metric].agg(["sum", "count", "mean"]).reset_index()
    overall = df[metric].mean()
    grouped["deviation_pct"] = ((grouped["mean"] - overall) / abs(overall) * 100).round(1)
    return grouped[abs(grouped["deviation_pct"]) >= 15].sort_values("deviation_pct", key=abs, ascending=False)
