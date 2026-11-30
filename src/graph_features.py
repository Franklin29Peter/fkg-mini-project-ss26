"""
graph_features.py

Graph-based feature extraction using NetworkX.

Authors: Franklin Peter Gara, Hemant Sharma
"""

import networkx as nx
import pandas as pd


class GraphFeatureExtractor:

    def __init__(self):

        self.graph = nx.DiGraph()

    # -----------------------------------------------------
    # Build Graph
    # -----------------------------------------------------

    def build_graph(self, df: pd.DataFrame):

        self.graph.clear()

        for _, row in df.iterrows():

            subject = row["subject"]
            obj = row["object"]
            predicate = row["predicate"]

            self.graph.add_edge(
                subject,
                obj,
                predicate=predicate
            )

    # -----------------------------------------------------
    # Extract Graph Features
    # -----------------------------------------------------

    def build_features(self, df: pd.DataFrame):

        self.build_graph(df)

        feature_df = df.copy()

        subject_out_degree = []
        object_in_degree = []
        total_degree = []
        subject_neighbors = []
        object_neighbors = []

        for _, row in feature_df.iterrows():

            s = row["subject"]
            o = row["object"]

            out_deg = self.graph.out_degree(s)
            in_deg = self.graph.in_degree(o)

            subject_out_degree.append(out_deg)
            object_in_degree.append(in_deg)

            total_degree.append(out_deg + in_deg)

            subject_neighbors.append(len(list(self.graph.neighbors(s))))

            object_neighbors.append(len(list(self.graph.predecessors(o))))

        feature_df["subject_out_degree"] = subject_out_degree
        feature_df["object_in_degree"] = object_in_degree
        feature_df["total_graph_degree"] = total_degree

        feature_df["subject_neighbor_count"] = subject_neighbors
        feature_df["object_neighbor_count"] = object_neighbors

        return feature_df