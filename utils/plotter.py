import matplotlib.pyplot as plt


def plot_stock_price(df, ticker: str):
    plt.figure(figsize=(12, 6))
    plt.plot(df["Date"], df["Close"], label="Preço de Fechamento")

    plt.title(f"{ticker} - Histórico de Preço")
    plt.xlabel("Data")
    plt.ylabel("Preço")
    plt.legend()

    plt.grid()
    plt.show()

def plot_forecast(model, forecast, ticker: str):
    fig = model.plot(forecast)

    plt.title(f"{ticker} - Previsão de Preço")
    plt.xlabel("Data")
    plt.ylabel("Preço")

    plt.grid()
    plt.show()

def plot_anomalies(df, ticker: str):
    import matplotlib.pyplot as plt

    plt.figure(figsize=(12, 6))

    plt.plot(df["Date"], df["Close"], label="Preço")

    anomalies = df[df["anomaly"] == 1]

    plt.scatter(
        anomalies["Date"],
        anomalies["Close"],
        color="red",
        label="Anomalias"
    )

    plt.title(f"{ticker} - Detecção de Anomalias")
    plt.legend()
    plt.grid()

    plt.show()