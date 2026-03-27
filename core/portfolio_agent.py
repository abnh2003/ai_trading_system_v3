class PortfolioAgent:
    def __init__(self, balance=1000):
        self.balance = balance
        self.risk_per_trade = 0.02

    def position_size(self, price):
        return (self.balance * self.risk_per_trade) / price