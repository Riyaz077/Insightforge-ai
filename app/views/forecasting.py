import streamlit as st
import plotly.graph_objects as go
from app.core import state
from app.core.analytics import detect_date_column
from app.core.forecasting import prepare_series, forecast_series
from app.ui.components import hero, empty_state

def render():
    hero("Predictive Analytics & Forecasting", "Project KPI trajectories with uncertainty-aware forecasting.")
    if not state.has_dataset():
        empty_state("Load a time-based dataset to generate forecasts.")
        return
    df, profile = state.dataset(), state.profile
    date_column = detect_date_column(df)
    if not date_column:
        st.warning("No date column was detected.")
        return
    metric = st.selectbox("KPI to forecast", profile["numeric"])
    horizon = st.select_slider("Forecast horizon", options=[7, 14, 30, 60, 90], value=30)
    if st.button("Generate forecast", type="primary"):
        with st.spinner("Training forecasting model..."):
            try:
                result = forecast_series(prepare_series(df, date_column, metric), horizon)
                column1, column2, column3 = st.columns(3)
                column1.metric("Forecast total", f"{result['total_forecast']:,.2f}")
                column2.metric("Next period", f"{result['next_value']:,.2f}")
                column3.metric("Direction", result["trend"].title())
                figure = go.Figure()
                figure.add_trace(go.Scatter(x=result["history"].index, y=result["history"], name="Historical"))
                figure.add_trace(go.Scatter(x=result["forecast"].index, y=result["forecast"], name="Forecast", line=dict(dash="dash")))
                figure.add_trace(go.Scatter(
                    x=list(result["upper"].index) + list(result["lower"].index[::-1]),
                    y=list(result["upper"]) + list(result["lower"][::-1]),
                    fill="toself",
                    line=dict(width=0),
                    name="95% interval",
                ))
                figure.update_layout(template="plotly_dark", height=430, title=f"{metric} forecast")
                st.plotly_chart(figure, use_container_width=True)
                forecast_df = result["forecast"].rename(metric).reset_index()
                forecast_df.columns = [date_column, metric]
                st.download_button("Download forecast", forecast_df.to_csv(index=False).encode(), "forecast.csv", "text/csv")
            except Exception as exc:
                st.error(str(exc))
