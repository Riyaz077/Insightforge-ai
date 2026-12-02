import warnings
import numpy as np
import pandas as pd
from statsmodels.tsa.holtwinters import ExponentialSmoothing

def prepare_series(df, date_column, metric):
    series = df.groupby(pd.Grouper(key=date_column, freq="D"))[metric].sum().dropna()
    if len(series) < 8:
        raise ValueError("At least eight daily periods are required for forecasting.")
    return series.astype(float)

def forecast_series(series, horizon=30):
    warnings.filterwarnings("ignore")
    seasonal = 7 if len(series) >= 21 else None
    try:
        model = ExponentialSmoothing(
            series,
            trend="add",
            seasonal="add" if seasonal else None,
            seasonal_periods=seasonal,
            initialization_method="estimated",
        ).fit()
        forecast = model.forecast(horizon)
        fitted = model.fittedvalues
    except Exception:
        x = np.arange(len(series))
        slope, intercept = np.polyfit(x, series.values, 1)
        forecast = pd.Series(
            intercept + slope * (x[-1] + np.arange(1, horizon + 1)),
            index=pd.date_range(series.index[-1], periods=horizon, freq="D"),
        )
        fitted = pd.Series(intercept + slope * x, index=series.index)
    residual = series - fitted
    sigma = float(np.sqrt(np.mean(residual ** 2))) if len(residual) else float(series.std() or 1)
    forecast.index = pd.date_range(series.index[-1] + pd.Timedelta(days=1), periods=horizon, freq="D")[:len(forecast)]
    return {
        "history": series,
        "forecast": forecast,
        "lower": forecast - 1.96 * sigma,
        "upper": forecast + 1.96 * sigma,
        "total_forecast": float(forecast.sum()),
        "next_value": float(forecast.iloc[0]),
        "trend": "increasing" if forecast.iloc[-1] > forecast.iloc[0] else "decreasing" if forecast.iloc[-1] < forecast.iloc[0] else "stable",
    }
