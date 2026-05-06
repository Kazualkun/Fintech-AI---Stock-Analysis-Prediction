import yfinance as yf
import pandas as pd


def load_stock_data(ticker: str, period: str = "1y") -> pd.DataFrame:
    """
    Baixa dados históricos de uma ação via Yahoo Finance
    """
    data = yf.download(ticker, period=period, auto_adjust=True)

    data = data.reset_index()

    # Forçar colunas simples (remove MultiIndex)
    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)

    if data.empty:
        raise ValueError(f"Não foi possível baixar dados para {ticker}")

    data.reset_index(inplace=True)

    return data