"""
train_model.py

Train and evaluate a Random Forest classifier.

Authors: Franklin Peter Gara, Hemant Sharma
Project: Knowledge Graph Fact Checking
"""

import joblib

from sklearn.ensemble import RandomForestClassifier

from sklearn.model_selection import GridSearchCV
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report,
    roc_auc_score,
)
from src.config import RANDOM_FOREST_MODEL
from src.config import RANDOM_STATE


class RandomForestTrainer:

    def __init__(self):

        self.model = RandomForestClassifier(

            n_estimators=200,

            random_state=RANDOM_STATE,

            max_depth=None,

            min_samples_split=2,

            min_samples_leaf=1,

            n_jobs=-1

        )

    # ----------------------------------------------------------
    # Train Model
    # ----------------------------------------------------------

    def train(self, X_train, y_train):

        print("=" * 60)
        print("Hyperparameter Tuning")
        print("=" * 60)

        parameter_grid = {

            "n_estimators": [100, 200, 300],

            "max_depth": [None, 10, 20],

            "min_samples_split": [2, 5],

            "min_samples_leaf": [1, 2]
        }

        grid = GridSearchCV(

            estimator=self.model,

            param_grid=parameter_grid,

            cv=5,

            scoring="roc_auc",

            n_jobs=-1

        )

        grid.fit(X_train, y_train)

        self.model = grid.best_estimator_

        print()

        print("Best Parameters")

        print(grid.best_params_)

        print()

        print("Best Cross Validation ROC AUC")

        print(grid.best_score_)

    # ----------------------------------------------------------
    # Evaluate
    # ----------------------------------------------------------

    # ----------------------------------------------------------
    # Predict
    # ----------------------------------------------------------

    def predict(self, X):

        return self.model.predict(X)

    # ----------------------------------------------------------
    # Predict Probability
    # ----------------------------------------------------------

    def predict_proba(self, X):

        return self.model.predict_proba(X)
    
    

    def evaluate(self, X_valid, y_valid):

        predictions = self.model.predict(X_valid)

        probabilities = self.model.predict_proba(X_valid)[:, 1]

        accuracy = accuracy_score(y_valid, predictions)

        precision = precision_score(y_valid, predictions)

        recall = recall_score(y_valid, predictions)

        f1 = f1_score(y_valid, predictions)

        roc_auc = roc_auc_score(y_valid, probabilities)

        print("=" * 60)
        print("Validation Results")
        print("=" * 60)

        print(f"Accuracy : {accuracy:.4f}")
        print(f"Precision: {precision:.4f}")
        print(f"Recall   : {recall:.4f}")
        print(f"F1 Score : {f1:.4f}")
        print(f"ROC AUC  : {roc_auc:.4f}")

        print()

        print("Confusion Matrix")

        print(confusion_matrix(y_valid, predictions))

        print()

        print(classification_report(
            y_valid,
            predictions,
            digits=4
        ))

    # ----------------------------------------------------------
    # Feature Importance
    # ----------------------------------------------------------

    def feature_importance(self, feature_names):

        importance = self.model.feature_importances_

        print("=" * 60)
        print("Feature Importance")
        print("=" * 60)

        for name, score in sorted(
            zip(feature_names, importance),
            key=lambda x: x[1],
            reverse=True
        ):

            print(f"{name:30s} {score:.4f}")

    # ----------------------------------------------------------
    # Save Model
    # ----------------------------------------------------------

    def save(self):

        RANDOM_FOREST_MODEL.parent.mkdir(
            exist_ok=True
        )

        joblib.dump(
            self.model,
            RANDOM_FOREST_MODEL
        )

        print()

        print("Model Saved")

        print(RANDOM_FOREST_MODEL)