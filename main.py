"""
main.py

Knowledge Graph Fact-Checking Engine — Mini-Project.

Given the SWC2017-style reified RDF training/test files, this script:
  1. Parses the .nt files into (subject, predicate, object, truth) facts.
  2. Builds simple corpus-level statistics and turns each fact into a
     numeric feature vector.
  3. Trains an ensemble classifier (Random Forest + Extra Trees +
     Gradient Boosting, soft voting) on the labelled training facts.
  4. Scores every test fact with a veracity value in [0, 1].
  5. Writes outputs/result.ttl in the exact format required by GERBIL:

        <Fact-URI> <http://swc2017.aksw.org/hasTruthValue> "value"^^<...#double> .

Usage:
    python main.py --train data/KG-2022-train.nt --test data/KG-2022-test.nt

See README.md for setup instructions and GERBIL submission steps.
"""

import argparse
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from sklearn.ensemble import (
    ExtraTreesClassifier,
    GradientBoostingClassifier,
    RandomForestClassifier,
    VotingClassifier,
)
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import train_test_split

RANDOM_STATE = 42

# --------------------------------------------------------------------------
# RDF vocabulary used by the reified statements
# --------------------------------------------------------------------------

RDF_SUBJECT = "http://www.w3.org/1999/02/22-rdf-syntax-ns#subject"
RDF_PREDICATE = "http://www.w3.org/1999/02/22-rdf-syntax-ns#predicate"
RDF_OBJECT = "http://www.w3.org/1999/02/22-rdf-syntax-ns#object"
TRUTH_PROPERTY = "http://swc2017.aksw.org/hasTruthValue"
RESULT_DATATYPE = "http://www.w3.org/2001/XMLSchema#double"

# Matches lines of the form:
#   <s> <p> <o> .
#   <s> <p> "literal"^^<datatype> .
TRIPLE_RE = re.compile(
    r'^<([^>]+)>\s+<([^>]+)>\s+(?:<([^>]+)>|"([^"]*)"(?:\^\^<[^>]+>)?)\s*\.\s*$'
)


# --------------------------------------------------------------------------
# 1. Parsing
# --------------------------------------------------------------------------

def parse_statements(path: Path) -> dict:
    """
    Streams an N-Triples (.nt) file and groups the fragmented reified
    rdf:Statement triples into one record per fact.

    Returns
    -------
    dict: {statement_uri: {"subject": str, "predicate": str, "object": str, "truth": float | None}}
    """
    statements = {}

    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue

            match = TRIPLE_RE.match(line)
            if not match:
                continue

            s, p, o_uri, o_literal = match.groups()

            record = statements.setdefault(
                s, {"subject": None, "predicate": None, "object": None, "truth": None}
            )

            if p == RDF_SUBJECT:
                record["subject"] = o_uri
            elif p == RDF_PREDICATE:
                record["predicate"] = o_uri
            elif p == RDF_OBJECT:
                record["object"] = o_uri
            elif p == TRUTH_PROPERTY:
                try:
                    record["truth"] = float(o_literal)
                except (TypeError, ValueError):
                    record["truth"] = None
            # rdf:type <rdf:Statement> triples are structural markers only; ignored.

    # Drop any incomplete fragments (should not normally happen).
    complete = {
        uri: rec
        for uri, rec in statements.items()
        if rec["subject"] and rec["predicate"] and rec["object"]
    }

    dropped = len(statements) - len(complete)
    if dropped:
        print(f"Warning: dropped {dropped} incomplete statement(s) while parsing {path.name}")

    return complete


# --------------------------------------------------------------------------
# 2. Corpus-level background statistics
# --------------------------------------------------------------------------

class BackgroundStatistics:
    """
    Simple corpus-level statistics computed from the union of the
    train + test triples, so that lookups are defined for both splits
    (no unseen-key issues at prediction time). Ground-truth labels are
    NOT used here, so this does not leak label information.
    """

    def __init__(self, triples):
        self.subject_freq = Counter()
        self.predicate_freq = Counter()
        self.object_freq = Counter()
        self.sp_count = Counter()               # (subject, predicate) -> count
        self.po_count = Counter()                # (predicate, object) -> count
        self.object_predicates = defaultdict(Counter)  # object -> Counter(predicate)

        for s, p, o in triples:
            self.subject_freq[s] += 1
            self.predicate_freq[p] += 1
            self.object_freq[o] += 1
            self.sp_count[(s, p)] += 1
            self.po_count[(p, o)] += 1
            self.object_predicates[o][p] += 1

    def predicate_object_affinity(self, predicate: str, obj: str) -> float:
        """How consistently `obj` is paired with `predicate` elsewhere (0-1);
        a cheap proxy for 'does this object make type-sense for this predicate'."""
        counts = self.object_predicates[obj]
        total = sum(counts.values())
        return counts[predicate] / total if total else 0.0


# --------------------------------------------------------------------------
# 3. Featurization
# --------------------------------------------------------------------------

class FactFeaturizer:
    """Turns (subject, predicate, object) triples into numeric feature vectors."""

    NUMERIC_FEATURES = 10

    def __init__(self, stats: BackgroundStatistics):
        self.stats = stats
        self.predicates = sorted(stats.predicate_freq.keys())
        self.predicate_index = {p: i for i, p in enumerate(self.predicates)}

    @property
    def n_features(self) -> int:
        return len(self.predicates) + self.NUMERIC_FEATURES

    def transform(self, triples) -> np.ndarray:
        n_pred = len(self.predicates)
        X = np.zeros((len(triples), n_pred + self.NUMERIC_FEATURES), dtype=np.float32)

        for i, (s, p, o) in enumerate(triples):
            idx = self.predicate_index.get(p)
            if idx is not None:
                X[i, idx] = 1.0

            base = n_pred
            X[i, base + 0] = math.log1p(self.stats.subject_freq[s])
            X[i, base + 1] = math.log1p(self.stats.object_freq[o])
            X[i, base + 2] = math.log1p(self.stats.predicate_freq[p])
            X[i, base + 3] = math.log1p(self.stats.sp_count[(s, p)])
            X[i, base + 4] = math.log1p(self.stats.po_count[(p, o)])
            X[i, base + 5] = self.stats.predicate_object_affinity(p, o)
            X[i, base + 6] = len(s)
            X[i, base + 7] = len(o)
            X[i, base + 8] = float(o in self.stats.subject_freq)  # object also seen as a subject
            X[i, base + 9] = float(s in self.stats.object_freq)   # subject also seen as an object

        return X


# --------------------------------------------------------------------------
# 4. Model
# --------------------------------------------------------------------------

def build_model() -> VotingClassifier:
    """A soft-voting ensemble of tree-based classifiers."""

    rf = RandomForestClassifier(
        n_estimators=400, max_depth=12, min_samples_leaf=2,
        random_state=RANDOM_STATE, n_jobs=-1,
    )
    et = ExtraTreesClassifier(
        n_estimators=400, max_depth=14, min_samples_leaf=2,
        random_state=RANDOM_STATE, n_jobs=-1,
    )
    gb = GradientBoostingClassifier(
        n_estimators=200, max_depth=3, learning_rate=0.05,
        random_state=RANDOM_STATE,
    )

    return VotingClassifier(estimators=[("rf", rf), ("et", et), ("gb", gb)], voting="soft")


def true_class_probabilities(model, X) -> np.ndarray:
    """
    Returns P(truth = 1) for each row.

    NOTE: we explicitly look up which column of predict_proba corresponds
    to class "1" instead of assuming it's always column index 1. Getting
    this backwards (i.e. writing P(false) instead of P(true)) is a classic
    bug that silently produces a near-zero ROC AUC on GERBIL.
    """
    true_idx = list(model.classes_).index(1)
    return model.predict_proba(X)[:, true_idx]


# --------------------------------------------------------------------------
# 5. Result file writer (GERBIL format)
# --------------------------------------------------------------------------

def write_result_file(statement_uris, probabilities, output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        for uri, prob in zip(statement_uris, probabilities):
            prob = min(max(float(prob), 0.0), 1.0)
            f.write(
                f'<{uri}> <{TRUTH_PROPERTY}> "{prob:.6f}"^^<{RESULT_DATATYPE}> .\n'
            )

    print(f"Wrote {len(statement_uris)} fact(s) to {output_path}")


# --------------------------------------------------------------------------
# 6. Main pipeline
# --------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description="Knowledge Graph fact-checking pipeline")
    parser.add_argument("--train", default="data/KG-2022-train.nt", help="Path to the training .nt file")
    parser.add_argument("--test", default="data/KG-2022-test.nt", help="Path to the test .nt file")
    parser.add_argument("--output", default="outputs/result.ttl", help="Where to write the GERBIL result file")
    parser.add_argument(
        "--validate", action="store_true",
        help="Hold out 20%% of the training facts to print a local ROC AUC estimate before the final fit",
    )
    args = parser.parse_args()

    train_path = Path(args.train)
    test_path = Path(args.test)
    output_path = Path(args.output)

    if not train_path.exists():
        raise FileNotFoundError(f"Training file not found: {train_path}")
    if not test_path.exists():
        raise FileNotFoundError(f"Test file not found: {test_path}")

    print("=" * 60)
    print("Loading data")
    print("=" * 60)
    train_statements = parse_statements(train_path)
    test_statements = parse_statements(test_path)
    print(f"Training facts parsed : {len(train_statements)}")
    print(f"Test facts parsed     : {len(test_statements)}")

    train_labeled = {
        uri: rec for uri, rec in train_statements.items() if rec["truth"] is not None
    }
    skipped = len(train_statements) - len(train_labeled)
    if skipped:
        print(f"Warning: {skipped} training fact(s) had no hasTruthValue and were skipped.")

    train_triples = [(r["subject"], r["predicate"], r["object"]) for r in train_labeled.values()]
    train_labels = [1 if r["truth"] > 0.5 else 0 for r in train_labeled.values()]

    test_uris = list(test_statements.keys())
    test_triples = [
        (test_statements[u]["subject"], test_statements[u]["predicate"], test_statements[u]["object"])
        for u in test_uris
    ]

    print()
    print("=" * 60)
    print("Building background statistics and features")
    print("=" * 60)
    stats = BackgroundStatistics(train_triples + test_triples)
    featurizer = FactFeaturizer(stats)
    print(f"Feature vector size: {featurizer.n_features} "
          f"({len(featurizer.predicates)} predicates + {FactFeaturizer.NUMERIC_FEATURES} numeric)")

    X_train = featurizer.transform(train_triples)
    y_train = np.array(train_labels)

    print()
    print("=" * 60)
    print("Training model")
    print("=" * 60)

    if args.validate:
        X_fit, X_hold, y_fit, y_hold = train_test_split(
            X_train, y_train, test_size=0.20, random_state=RANDOM_STATE, stratify=y_train
        )
        probe_model = build_model()
        probe_model.fit(X_fit, y_fit)
        hold_auc = roc_auc_score(y_hold, true_class_probabilities(probe_model, X_hold))
        print(f"Held-out validation ROC AUC (20% split): {hold_auc:.4f}")
        print("Refitting on the full training set for the final submission...")

    model = build_model()
    model.fit(X_train, y_train)

    print()
    print("=" * 60)
    print("Scoring test facts")
    print("=" * 60)
    X_test = featurizer.transform(test_triples)
    probabilities = true_class_probabilities(model, X_test)

    print(f"Predicted probability range: [{probabilities.min():.4f}, {probabilities.max():.4f}], "
          f"mean {probabilities.mean():.4f}")

    print()
    print("=" * 60)
    print("Writing result.ttl")
    print("=" * 60)
    write_result_file(test_uris, probabilities, output_path)

    print()
    print("Done. Upload this file to GERBIL:")
    print(f"  {output_path.resolve()}")


if __name__ == "__main__":
    main()