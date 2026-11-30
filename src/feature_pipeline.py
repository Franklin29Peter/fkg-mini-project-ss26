"""
feature_pipeline.py

Combines all feature engineering modules into one pipeline.

Authors: Franklin Peter Gara, Hemant Sharma
Project: Knowledge Graph Fact Checking
"""

import pandas as pd

from src.rdf_features import RDFFeatureExtractor
from src.graph_features import GraphFeatureExtractor


class FeaturePipeline:

    def __init__(self):

        self.rdf_extractor = RDFFeatureExtractor()

        self.graph_extractor = GraphFeatureExtractor()

    # ---------------------------------------------------------
    # Build Complete Feature Matrix
    # ---------------------------------------------------------

    def build(self, df: pd.DataFrame):

        print("=" * 60)
        print("Starting Feature Pipeline")
        print("=" * 60)

        # ----------------------------
        # RDF Features
        # ----------------------------

        print("Extracting RDF Features...")

        df = self.rdf_extractor.build_features(df)

        print(f"Columns after RDF Features: {df.shape[1]}")

        # ----------------------------
        # Graph Features
        # ----------------------------

        print("Extracting Graph Features...")

        df = self.graph_extractor.build_features(df)

        print(f"Columns after Graph Features: {df.shape[1]}")

        print("=" * 60)
        print("Feature Pipeline Completed")
        print("=" * 60)

        return df