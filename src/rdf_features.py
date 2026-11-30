"""
rdf_features.py

Extract RDF-based numerical features from the parsed dataset.
"""

import pandas as pd


class RDFFeatureExtractor:

    def __init__(self):
        pass

    # ---------------------------------------------------------
    # Build RDF Features
    # ---------------------------------------------------------

    def build_features(self, df: pd.DataFrame):

        feature_df = df.copy()

        # ---------------------------------------------
        # Subject Frequency
        # ---------------------------------------------

        subject_freq = feature_df["subject"].value_counts()

        feature_df["subject_frequency"] = (
            feature_df["subject"]
            .map(subject_freq)
            .astype(int)
        )

        # ---------------------------------------------
        # Object Frequency
        # ---------------------------------------------

        object_freq = feature_df["object"].value_counts()

        feature_df["object_frequency"] = (
            feature_df["object"]
            .map(object_freq)
            .astype(int)
        )

        # ---------------------------------------------
        # Predicate Frequency
        # ---------------------------------------------

        predicate_freq = feature_df["predicate"].value_counts()

        feature_df["predicate_frequency"] = (
            feature_df["predicate"]
            .map(predicate_freq)
            .astype(int)
        )

        # ---------------------------------------------
        # URI Lengths
        # ---------------------------------------------

        feature_df["subject_uri_length"] = (
            feature_df["subject"]
            .str.len()
        )

        feature_df["predicate_uri_length"] = (
            feature_df["predicate"]
            .str.len()
        )

        feature_df["object_uri_length"] = (
            feature_df["object"]
            .str.len()
        )

        # ---------------------------------------------
        # Connectivity Features
        # ---------------------------------------------

        subject_set = set(feature_df["subject"])

        object_set = set(feature_df["object"])

        feature_df["subject_is_object"] = (
            feature_df["subject"]
            .isin(object_set)
            .astype(int)
        )

        feature_df["object_is_subject"] = (
            feature_df["object"]
            .isin(subject_set)
            .astype(int)
        )

        return feature_df