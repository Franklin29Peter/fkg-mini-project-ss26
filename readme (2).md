# Knowledge Graph Fact-Checking — Mini-Project

A fact-checking engine that scores each fact in a knowledge graph with a
veracity value in `[0, 1]` (0 = false, 1 = true), and writes the result in
the `result.ttl` format required by GERBIL.

Everything is in a single script, `main.py` — no notebooks, no extra
project modules.

## 1. Requirements

- Python 3.9+

## 2. Setup

```bash
# (optional but recommended) create a virtual environment
python3 -m venv venv
source venv/bin/activate      # on Windows: venv\Scripts\activate

# install dependencies
pip install -r requirements.txt
```

## 3. Data

Place the two provided `.nt` files anywhere you like, e.g.:

```
data/
├── KG-2022-train.nt
└── KG-2022-test.nt
```

## 4. Run

```bash
python main.py --train data/KG-2022-train.nt --test data/KG-2022-test.nt --output outputs/result.ttl
```

Add `--validate` to also print a quick local ROC AUC estimate (computed on
a held-out 20% of the training facts) before the final model is refit on
all of the training data:

```bash
python main.py --train data/KG-2022-train.nt --test data/KG-2022-test.nt --validate
```

All arguments have sensible defaults (`data/KG-2022-train.nt`,
`data/KG-2022-test.nt`, `outputs/result.ttl`), so `python main.py` alone
works if you use that folder layout.

## 5. What the script does

1. **Parses** both `.nt` files (the reified `rdf:Statement` triples) into
   one record per fact: `(statement_uri, subject, predicate, object, truth)`.
2. **Builds features** from corpus-level statistics over train + test
   combined (frequencies, subject/predicate/object co-occurrence counts,
   a predicate one-hot encoding, and a predicate–object "type affinity"
   score) — no ground-truth labels are used for this step, so there is no
   leakage.
3. **Trains** a soft-voting ensemble of a Random Forest, an Extra Trees,
   and a Gradient Boosting classifier on the labelled training facts.
4. **Scores** every test fact with `P(truth = 1)`.
5. **Writes** `outputs/result.ttl`, one line per fact:

   ```
   <http://swc2017.aksw.org/task2/dataset/3892429> <http://swc2017.aksw.org/hasTruthValue> "0.890100"^^<http://www.w3.org/2001/XMLSchema#double> .
   ```

## 6. Submitting to GERBIL

1. Go to <http://gerbil-kbc.aksw.org/gerbil/config>.
2. Choose **Fact Checking** as the experiment type.
3. Enter your team name and an email address.
4. Upload `outputs/result.ttl`.
5. Choose **SW 2022 Train** as the reference dataset while you're still
   testing (only use **SW 2022 Test** once you're ready for the final
   submission — the reference dataset must match the file (train vs.
   test) you actually scored).
6. Agree to publish your result and to the disclaimer, then submit.

## 7. Troubleshooting a very low / near-zero ROC AUC

If GERBIL reports an AUC close to 0 (rather than the ~0.5 you'd expect
from a random guess), it almost always means the file is technically
valid but the *values are backwards or mismatched*, not that the model
is unusually bad. Check, in order:

- **Inverted probabilities.** The most common cause: writing `P(false)`
  instead of `P(true)`. `main.py` guards against this explicitly by
  looking up the index of class `1` in `model.classes_` rather than
  assuming column `1` of `predict_proba` — but if you modify the script,
  keep this check.
- **Wrong reference dataset.** Make sure the GERBIL reference dataset
  matches the file you uploaded — predictions for the *test* facts
  scored against the *train* reference (or vice-versa) will look almost
  random/meaningless since the statement URIs won't line up.
- **Every test fact is present exactly once.** `main.py` writes one line
  per parsed test statement; if you post-process the file, make sure you
  don't drop or duplicate any.
- **Correct property and datatype.** The property must be exactly
  `http://swc2017.aksw.org/hasTruthValue` and the datatype exactly
  `http://www.w3.org/2001/XMLSchema#double` (not `float`, and not a
  bare number without a datatype).
- **"The annotator couldn't be loaded".** This means the file failed to
  parse — run it through an RDF/Turtle validator; usually caused by a
  missing `<...>` around a URI, a missing trailing `.`, or a stray
  blank line in the middle of a triple.