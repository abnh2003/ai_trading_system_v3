class RiskAgent:
    def evaluate(self, confidence, volatility, balance):
        if confidence < 0.6:
            return False
        if volatility > 0.03:
            return False
        if balance < 50:
            return False
        return True