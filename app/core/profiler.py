import numpy as np
import pandas as pd

def profile_dataset(df):
    numeric = df.select_dtypes(include=[np.number]).columns.tolist()
    categorical = df.select_dtypes(exclude=[np.number, "datetime"]).columns.tolist()
    dates = df.select_dtypes(include=["datetime", "datetimetz"]).columns.tolist()
    missing = df.isna().sum()
    duplicates = int(df.duplicated().sum())
    quality = 100
    quality -= float(missing.sum() / max(len(df) * len(df.columns), 1) * 100)
    quality -= min(20, duplicates / max(len(df), 1) * 100)
    quality = max(0, round(quality, 1))
    stats = {}
    for column in numeric:
        values = df[column].dropna()
        if values.empty:
            continue
        q1, q3 = values.quantile([0.25, 0.75])
        iqr = q3 - q1
        stats[column] = {
            "count": int(values.count()),
            "mean": float(values.mean()),
            "median": float(values.median()),
            "std": float(values.std()),
            "min": float(values.min()),
            "max": float(values.max()),
            "outliers": int(((values < q1 - 1.5 * iqr) | (values > q3 + 1.5 * iqr)).sum()),
        }
    issues = []
    if missing.sum():
        issues.append({
            "severity": "High" if missing.max() / len(df) > 0.2 else "Medium",
            "issue": "Missing values",
            "detail": missing[missing > 0].head(8).to_dict(),
        })
    if duplicates:
        issues.append({"severity": "Medium", "issue": "Duplicate rows", "detail": f"{duplicates} duplicate records detected."})
    for column, values in stats.items():
        if values["outliers"]:
            issues.append({"severity": "Low", "issue": f"Potential outliers in {column}", "detail": f"{values['outliers']} observations outside the IQR fence."})
    correlations = df[numeric].corr(numeric_only=True) if len(numeric) > 1 else pd.DataFrame()
    return {
        "rows": len(df),
        "columns": len(df.columns),
        "numeric": numeric,
        "categorical": categorical,
        "dates": dates,
        "missing": missing,
        "duplicates": duplicates,
        "quality_score": quality,
        "numeric_stats": stats,
        "correlations": correlations,
        "issues": issues,
    }
