"""
config.py

Stores all project paths and configuration variables.

Authors: Franklin Peter Gara, Hemant Sharma
Project: Knowledge Graph Fact Checking
"""

from pathlib import Path

# --------------------------------------------------
# Project Root
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

# --------------------------------------------------
# Data
# --------------------------------------------------

RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DATA_DIR = PROJECT_ROOT / "data" / "processed"

TRAIN_FILE = RAW_DATA_DIR / "KG-2022-train.nt"
TEST_FILE = RAW_DATA_DIR / "KG-2022-test.nt"

TRAIN_DF = PROCESSED_DATA_DIR / "train_dataframe.csv"
TEST_DF = PROCESSED_DATA_DIR / "test_dataframe.csv"

# --------------------------------------------------
# Models
# --------------------------------------------------

MODEL_DIR = PROJECT_ROOT / "models"

RANDOM_FOREST_MODEL = MODEL_DIR / "random_forest.pkl"

# --------------------------------------------------
# Outputs
# --------------------------------------------------

OUTPUT_DIR = PROJECT_ROOT / "outputs"

TRAIN_FEATURES = OUTPUT_DIR / "train_features.csv"
TEST_FEATURES = OUTPUT_DIR / "test_features.csv"

# PREDICTIONS = OUTPUT_DIR / "prediction.csv"
PREDICTION_FILE = OUTPUT_DIR / "prediction.csv"

# RESULT_TTL = OUTPUT_DIR / "result.ttl"
RESULT_FILE = OUTPUT_DIR / "result.ttl"

# --------------------------------------------------
# Figures
# --------------------------------------------------

FIGURES_DIR = OUTPUT_DIR / "figures"

# --------------------------------------------------
# Random State
# --------------------------------------------------

RANDOM_STATE = 42