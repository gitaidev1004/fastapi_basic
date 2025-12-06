import pandas as pd
try:
    from prophet import Prophet
except Exception:
    Prophet = None

_model = None
_forecast = None

def train_prophet(path):
    global _model, _forecast
    df = pd.read_csv(path)
    df_prophet = df.rename(columns={'판매일자':'ds','판매금액':'y'})[['ds','y']].dropna()
    if Prophet is None:
        return None
    _model = Prophet()
    _model.fit(df_prophet)
    future = _model.make_future_dataframe(periods=30)
    _forecast = _model.predict(future)
    return _forecast

def get_forecast_df(periods=30):
    global _model, _forecast
    if _forecast is None:
        res = train_prophet("data/sales.csv")
        if res is None:
            import pandas as pd
            return pd.DataFrame(columns=['ds','yhat'])
    return _forecast
