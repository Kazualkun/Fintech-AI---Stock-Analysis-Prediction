# 📊 Fintech AI - Stock Analysis & Prediction

Projeto de análise de ativos financeiros utilizando Machine Learning e Inteligência Artificial.

---

## Visão Geral

Este projeto simula um sistema de análise quantitativa de mercado financeiro, capaz de:

* Coletar dados históricos de ações
* Prever preços futuros (curto prazo)
* Avaliar risco do ativo
* Detectar comportamentos anômalos

---

## Fonte de Dados

Os dados são obtidos via Yahoo Finance utilizando a biblioteca `yfinance`.

> Utilizamos **preços de fechamento ajustados (Adjusted Close)**, que consideram dividendos e splits, garantindo maior precisão na análise.

---

## Funcionalidades

### Visualização

* Gráfico histórico do ativo

### Previsão de Preços

* Modelo: Facebook Prophet
* Previsão de curto prazo com intervalos de confiança

### Análise de Risco

* Volatilidade anualizada
* Retorno médio
* Drawdown máximo
* Sharpe Ratio
* Classificação automática de risco

### Detecção de Anomalias

* Modelo: Isolation Forest
* Identificação de movimentos fora do padrão

---

## Tecnologias

* Python
* Pandas / NumPy
* yFinance
* Prophet
* Scikit-learn
* Matplotlib

---

## Como Executar

```bash
git clone <seu-repo>
cd fintech-ai

python -m venv venv
venv\Scripts\activate  # Windows

pip install -r requirements.txt
python main.py
```

---

## Estrutura do Projeto

```
fintech-ai/
│
├── models/
├── services/
├── utils/
├── data/
├── main.py
└── requirements.txt
```

---

## 🚀 Próximos Passos

* Dashboard interativo (Streamlit)
* API com FastAPI
* Integração com LLM para explicações inteligentes

---

## 👨‍💻 Autor

Projeto desenvolvido para estudo e portfólio na área de Data Science / Machine Learning.
