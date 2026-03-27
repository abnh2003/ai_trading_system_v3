import pandas as pd
import ta

from core.data_agent import DataAgent
from core.execution_agent import ExecutionAgent
from core.risk_agent import RiskAgent
from core.portfolio_agent import PortfolioAgent

from ai.ml_model import MLModel
from ai.rl_agent import RLAgent
from ai.ensemble import combine

from config.settings import *

# === Agents ===
data_agent = DataAgent()
exec_agent = ExecutionAgent(API_KEY, SECRET)
risk_agent = RiskAgent()
portfolio = PortfolioAgent()
ml = MLModel()
rl = RLAgent()

# === Data ===
df = data_agent.fetch(SYMBOL, TIMEFRAME)

# === Features ===
df['rsi'] = ta.momentum.RSIIndicator(df['close']).rsi()
df['ema'] = ta.trend.EMAIndicator(df['close']).ema_indicator()
df['macd'] = ta.trend.MACD(df['close']).macd()
df['volatility'] = df['close'].pct_change().rolling(10).std()

df.dropna(inplace=True)

# === Target ===
df['target'] = (df['close'].shift(-1) > df['close']).astype(int)
df.dropna(inplace=True)

X = df[['rsi','ema','macd','volatility']].values
y = df['target'].values

ml.train(X, y)

# === Prediction ===
last_X = X[-1:]
ml_pred = ml.predict(last_X)

# Pattern بسيط
pattern = [0.4,0.6]

# RL weight
weight = rl.weight()

final = combine(ml_pred, pattern, weight)

confidence = abs(final[1] - final[0])
decision = "BUY" if final[1] > final[0] else "SELL"

price = df['close'].iloc[-1]
volatility = df['volatility'].iloc[-1]

# === Risk Check ===
if risk_agent.evaluate(confidence, volatility, portfolio.balance):
    size = portfolio.position_size(price)

    if decision == "BUY":
        exec_agent.market_buy(SYMBOL, size)
    else:
        exec_agent.market_sell(SYMBOL, size)

    print("TRADE EXECUTED:", decision)

else:
    print("Confidence:", confidence)
    print("Volatility:", volatility)
    print("Decision:", decision)
    print("NO TRADE")