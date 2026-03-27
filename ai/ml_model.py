import numpy as np
from sklearn.linear_model import SGDClassifier

class MLModel:
    def __init__(self):
        self.model = SGDClassifier(loss='log_loss')

    def train(self, X, y):
        self.model.partial_fit(X, y, classes=np.array([0,1]))

    def predict(self, X):
        return self.model.predict_proba(X)[0]