from services.data_loader import load_stock_data
from utils.plotter import plot_stock_price, plot_forecast
from models.risk.risk_model import generate_risk_report
from models.anomaly.anomaly_model import prepare_features, detect_anomalies
from utils.plotter import plot_anomalies

from models.forecasting.prophet_model import (
    prepare_data,
    train_prophet_model,
    make_future_predictions
)


def main():
    ticker = "PETR4.SA"

    print(f"Baixando dados de {ticker}...")
    df = load_stock_data(ticker)

    # Plot histórico
    plot_stock_price(df, ticker)

    print("Preparando dados para Prophet...")
    prophet_df = prepare_data(df)

    print("Treinando modelo...")
    model = train_prophet_model(prophet_df)

    print("Gerando previsões...")
    forecast = make_future_predictions(model, periods=7)

    print(forecast[["ds", "yhat", "yhat_lower", "yhat_upper"]].tail())

    plot_forecast(model, forecast, ticker)

    print("\nCalculando risco...")
    risk = generate_risk_report(df)

    print("\n📊 RELATÓRIO DE RISCO:")
    print(f"Volatilidade: {risk['volatility']:.2f}")
    print(f"Retorno Médio: {risk['mean_return']:.2f}")
    print(f"Drawdown Máximo: {risk['max_drawdown']:.2f}")
    print(f"Sharpe Ratio: {risk['sharpe_ratio']:.2f}")
    print(f"⚠️ Nível de Risco: {risk['risk_level']}")
    print("\nDetectando anomalias...")

    features_df = prepare_features(df)
    anomaly_df = detect_anomalies(features_df)

    print(f"Total de anomalias detectadas: {anomaly_df['anomaly'].sum()}")

    plot_anomalies(anomaly_df, ticker)

if __name__ == "__main__":
    main()

