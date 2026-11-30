"""
predict.py

Generate predictions for the test knowledge graph.

Author: Franklin Peter
Project: Knowledge Graph Fact Checking
"""

import pandas as pd
import joblib

from src.config import RANDOM_FOREST_MODEL


class Predictor:

    def __init__(self):

        self.model = joblib.load(RANDOM_FOREST_MODEL)

    # ----------------------------------------------------------
    # Predict Labels
    # ----------------------------------------------------------

    def predict(self, X):

        return self.model.predict(X)

    # ----------------------------------------------------------
    # Predict Probabilities
    # ----------------------------------------------------------

    def predict_proba(self, X):

        return self.model.predict_proba(X)