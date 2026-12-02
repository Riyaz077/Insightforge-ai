from app.core.analytics import correlations, detect_date_column, trend_analysis

def investigate(df, metric, dimension=None, date_column=None):
    findings = []
    if metric not in df:
        return findings
    if date_column:
        trend = trend_analysis(df, date_column, metric)
        if trend:
            findings.append({
                "factor": "Time trend",
                "evidence": f"{metric} is {trend['direction']} with a net change of {trend['change']:,.2f}.",
                "impact": abs(trend["change"]),
                "action": "Compare the current period with the prior comparable period and monitor leading indicators.",
            })
    if dimension and dimension in df:
        grouped = df.groupby(dimension, dropna=False)[metric].agg(["sum", "mean", "count"]).sort_values("sum", ascending=False)
        for segment, row in grouped.head(3).iterrows():
            share = row["sum"] / max(df[metric].sum(), 1e-9) * 100
            findings.append({
                "factor": f"{dimension}: {segment}",
                "evidence": f"Contributes {share:.1f}% of total {metric}.",
                "impact": float(row["sum"]),
                "action": f"Review operational and commercial drivers for {segment}.",
            })
    for _, row in correlations(df, metric, 0.2).head(3).iterrows():
        findings.append({
            "factor": row["feature"],
            "evidence": f"Correlation with {metric} is {row['correlation']:.2f}.",
            "impact": abs(row["correlation"]),
            "action": f"Assess whether changes in {row['feature']} precede movements in {metric}.",
        })
    return sorted(findings, key=lambda item: item["impact"], reverse=True)[:8]
