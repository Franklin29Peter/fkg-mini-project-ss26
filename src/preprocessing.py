"""
preprocessing.py

Prepare the feature matrix for machine learning.

Authors: Franklin Peter Gara, Hemant Sharma
Project: Knowledge Graph Fact Checking
"""

import pandas as pd

from sklearn.model_selection import train_test_split

from src.config import RANDOM_STATE


class DataPreprocessor:

    def __init__(self):
        pass

    # ---------------------------------------------------------
    # Prepare Data
    # ---------------------------------------------------------

    def prepare(self, feature_df: pd.DataFrame):

        feature_columns = [
            "subject_frequency",
            "object_frequency",
            "predicate_frequency",
            "subject_uri_length",
            "predicate_uri_length",
            "object_uri_length",
            "subject_is_object",
            "object_is_subject",
            "subject_out_degree",
            "object_in_degree",
            "total_graph_degree",
            "subject_neighbor_count",
            "object_neighbor_count"
        ]

        X = feature_df[feature_columns]

        y = feature_df["truth"]

        return X, y

    # ---------------------------------------------------------
    # Train/Test Split
    # ---------------------------------------------------------

    def split(self, X, y):

        return train_test_split(
            X,
            y,
            test_size=0.20,
            random_state=RANDOM_STATE,
            stratify=y
        )