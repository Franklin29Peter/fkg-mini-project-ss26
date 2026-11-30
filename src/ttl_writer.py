"""
ttl_writer.py

Generate result.ttl for GERBIL.

Authors: Franklin Peter Gara, Hemant Sharma
Project: Knowledge Graph Fact Checking
"""

from pathlib import Path

from src.config import RESULT_FILE


class TTLWriter:

    def __init__(self):

        self.truth_property = (
            "http://swc2017.aksw.org/hasTruthValue"
        )

        self.double_type = (
            "http://www.w3.org/2001/XMLSchema#double"
        )

    # ---------------------------------------------------------
    # Write TTL
    # ---------------------------------------------------------

    def write(self, prediction_df):

        RESULT_FILE.parent.mkdir(
            exist_ok=True
        )

        with open(
            RESULT_FILE,
            "w",
            encoding="utf-8"
        ) as f:

            for _, row in prediction_df.iterrows():

                statement = row["statement_uri"]

                probability = float(
                    row["probability_true"]
                )

                line = (
                    f"<{statement}> "
                    f"<{self.truth_property}> "
                    f"\"{probability:.6f}\"^^"
                    f"<{self.double_type}> .\n"
                )

                f.write(line)

        print("=" * 60)
        print("TTL File Generated")
        print("=" * 60)
        print(RESULT_FILE)