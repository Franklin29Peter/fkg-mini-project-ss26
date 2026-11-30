"""
parser.py

Knowledge Graph Parser

Loads RDF (.nt) files and converts RDF reified statements
into a machine learning friendly DataFrame.

Authors: Franklin Peter Gara, Hemant Sharma
Project: Knowledge Graph Fact Checking
"""

import pandas as pd
from rdflib import Graph


class RDFParser:

    def __init__(self):
        pass

    # ==========================================================
    # Load RDF Graph
    # ==========================================================

    def load_graph(self, file_path):
        """
        Load an RDF graph from an N-Triples (.nt) file.
        """

        graph = Graph()

        with open(file_path, "r", encoding="utf-8") as f:
            graph.parse(file=f, format="nt")

        return graph

    # ==========================================================
    # Graph Statistics
    # ==========================================================

    def print_graph_statistics(self, graph):

        print("=" * 60)
        print("Graph Statistics")
        print("=" * 60)

        print(f"Number of RDF triples : {len(graph)}")

        subjects = set()
        predicates = set()
        objects = set()

        for s, p, o in graph:
            subjects.add(s)
            predicates.add(p)
            objects.add(o)

        print(f"Unique Subjects   : {len(subjects)}")
        print(f"Unique Predicates : {len(predicates)}")
        print(f"Unique Objects    : {len(objects)}")

        print("=" * 60)

    # ==========================================================
    # Print Sample Triples
    # ==========================================================

    def print_sample_triples(self, graph, n=10):

        print("\nSample RDF Triples\n")

        for i, (s, p, o) in enumerate(graph):

            print(f"Subject   : {s}")
            print(f"Predicate : {p}")
            print(f"Object    : {o}")
            print("-" * 60)

            if i + 1 >= n:
                break

    # ==========================================================
    # Extract Statements
    # ==========================================================

    def extract_statements(self, graph):
        """
        Groups RDF triples that belong to the same RDF Statement.

        Returns
        -------
        dict
            {
                statement_uri:
                {
                    subject,
                    predicate,
                    object,
                    truth
                }
            }
        """

        statements = {}

        for s, p, o in graph:

            statement_uri = str(s)
            predicate_uri = str(p)
            object_value = str(o)

            # Create dictionary for this statement if needed
            if statement_uri not in statements:

                statements[statement_uri] = {
                    "subject": None,
                    "predicate": None,
                    "object": None,
                    "truth": None
                }

            # rdf:subject
            if predicate_uri.endswith("#subject"):

                statements[statement_uri]["subject"] = object_value

            # rdf:predicate
            elif predicate_uri.endswith("#predicate"):

                statements[statement_uri]["predicate"] = object_value

            # rdf:object
            elif predicate_uri.endswith("#object"):

                statements[statement_uri]["object"] = object_value

            # hasTruthValue
            elif predicate_uri.endswith("hasTruthValue"):

                try:
                    statements[statement_uri]["truth"] = float(object_value)
                except ValueError:
                    statements[statement_uri]["truth"] = None

        return statements

    # ==========================================================
    # Convert Dictionary -> DataFrame
    # ==========================================================

    def create_dataframe(self, statements):

        rows = []

        for statement_uri, values in statements.items():

            rows.append({

                "statement_uri": statement_uri,

                "subject": values["subject"],

                "predicate": values["predicate"],

                "object": values["object"],

                "truth": values["truth"]

            })

        df = pd.DataFrame(rows)

        return df

    # ==========================================================
    # Save DataFrame
    # ==========================================================

    def save_dataframe(self, df, file_path):

        df.to_csv(file_path, index=False)

        print("\nDataFrame saved successfully.")
        print(file_path)