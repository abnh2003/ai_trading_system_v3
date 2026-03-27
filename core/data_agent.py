import ccxt
import pandas as pd

class DataAgent:
    def __init__(self):
        self.exchange = ccxt.binance()

    def fetch(self, symbol='BTC/USDT', timeframe='1m', limit=300):
        data = self.exchange.fetch_ohlcv(symbol, timeframe, limit=limit)
        df = pd.DataFrame(data, columns=['time','open','high','low','close','volume'])
        df['time'] = pd.to_datetime(df['time'], unit='ms')
        return df