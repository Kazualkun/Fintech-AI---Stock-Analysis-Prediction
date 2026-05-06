from prophet import Prophet
import pandas as pd


def prepare_data(df):
    prophet_df = df[["Date", "Close"]].copy()

    # Garantir datetime
    prophet_df["Date"] = pd.to_datetime(prophet_df["Date"])

    # 🔥 CORREÇÃO CRÍTICA AQUI
    if isinstance(prophet_df["Close"], pd.DataFrame):
        prophet_df["Close"] = prophet_df["Close"].squeeze()

    prophet_df["Close"] = pd.to_numeric(prophet_df["Close"], errors="coerce")

    prophet_df = prophet_df.dropna()

    prophet_df.rename(columns={"Date": "ds", "Close": "y"}, inplace=True)

    return prophet_df

def train_prophet_model(df: pd.DataFrame) -> Prophet:
    """
    Treina o modelo Prophet
    """
    model = Prophet(daily_seasonality=True)
    print(df.dtypes)
    print(df.head())
    model.fit(df)

    return model


def make_future_predictions(model: Prophet, periods: int = 7) -> pd.DataFrame:
    """
    Gera previsões futuras
    """
    future = model.make_future_dataframe(periods=periods)
    forecast = model.predict(future)

    return forecast