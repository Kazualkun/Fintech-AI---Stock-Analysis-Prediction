import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest


def prepare_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Cria features para detectar anomalias
    """

    data = df.copy()

    # Retorno diário
    data["returns"] = data["Close"].pct_change()

    # Média móvel
    data["ma_5"] = data["Close"].rolling(window=5).mean()

    # Volatilidade rolling
    data["volatility"] = data["returns"].rolling(window=5).std()

    data = data.dropna()

    return data


def detect_anomalies(df: pd.DataFrame):
    """
    Detecta anomalias usando Isolation Forest
    """

    features = df[["returns", "ma_5", "volatility"]]

    model = IsolationForest(contamination=0.05, random_state=42)
    df["anomaly"] = model.fit_predict(features)

    # -1 = anomalia | 1 = normal
    df["anomaly"] = df["anomaly"].apply(lambda x: 1 if x == -1 else 0)

    return df