import pandas as pd
import numpy as np


def calculate_returns(df: pd.DataFrame) -> pd.Series:
    return df["Close"].pct_change().dropna()


def calculate_volatility(returns: pd.Series) -> float:
    return np.std(returns) * np.sqrt(252)  # anualizada


def calculate_mean_return(returns: pd.Series) -> float:
    return np.mean(returns) * 252


def calculate_max_drawdown(df: pd.DataFrame) -> float:
    cumulative = (1 + df["Close"].pct_change()).cumprod()
    peak = cumulative.cummax()
    drawdown = (cumulative - peak) / peak

    return drawdown.min()


def calculate_sharpe_ratio(returns: pd.Series, risk_free_rate=0.02) -> float:
    excess_return = calculate_mean_return(returns) - risk_free_rate
    volatility = calculate_volatility(returns)

    if volatility == 0:
        return 0

    return excess_return / volatility


def classify_risk(volatility, drawdown, sharpe) -> str:
    """
    Classificação simples baseada em regras
    """

    if volatility > 0.4 or drawdown < -0.3:
        return "ALTO"

    elif volatility > 0.2 or drawdown < -0.15:
        return "MÉDIO"

    else:
        return "BAIXO"


def generate_risk_report(df: pd.DataFrame) -> dict:
    returns = calculate_returns(df)

    volatility = calculate_volatility(returns)
    mean_return = calculate_mean_return(returns)
    drawdown = calculate_max_drawdown(df)
    sharpe = calculate_sharpe_ratio(returns)

    risk_level = classify_risk(volatility, drawdown, sharpe)

    return {
        "volatility": volatility,
        "mean_return": mean_return,
        "max_drawdown": drawdown,
        "sharpe_ratio": sharpe,
        "risk_level": risk_level
    }