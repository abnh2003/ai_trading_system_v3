class RLAgent:
    def __init__(self):
        self.reward = 0

    def update(self, prediction, actual):
        if prediction == actual:
            self.reward += 1
        else:
            self.reward -= 1

    def weight(self):
        return max(0.5, min(1.5, 1 + self.reward * 0.01))