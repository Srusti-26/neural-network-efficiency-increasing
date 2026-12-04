"""Extra datasets for the ATCP++ study + a dispatcher that falls back to the repo's own `src.data.get_loaders`.

New datasets (all numeric, no preprocessing beyond the repo's train-only z-scoring):
  digits (scikit-learn, no file), pima / vehicle / ionosphere / spambase (CSV files in data/).
All of them go through the repo's `_standardize_split`, i.e. the SAME leak-free preprocessing as every other dataset
(stratified 80/20 split, random_state=42, mean/std fitted on the training split only).
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.preprocessing import LabelEncoder

from src import config as cfg
from src.data import _loaders_from_split, _standardize_split
from src.data import get_loaders as _repo_get_loaders

DATA_DIR = cfg.ROOT / "data"
EXT_HIDDEN_DIMS = {n: [64, 32] for n in ("digits", "pima", "vehicle", "ionosphere", "spambase")}   # one fixed rule, no tuning


def load_digits():
    """scikit-learn 8x8 handwritten digits: 1797 samples, 64 features, 10 classes (ships with scikit-learn)."""
    from sklearn.datasets import load_digits as _sk
    d = _sk()
    X_train, X_test, y_train, y_test = _standardize_split(d.data, d.target)
    return X_train, X_test, y_train, y_test, [f"px{i}" for i in range(64)], [str(c) for c in d.target_names]


def load_pima(csv_path=None):
    """Pima Indians Diabetes: 768 x 8 numeric features, binary label (500 / 268), headerless CSV, label last.
    Impossible zeros (glucose, blood pressure, BMI, ...) are left as they are (standard practice)."""
    df = pd.read_csv(csv_path or DATA_DIR / "data_pima.csv", header=None)
    if np.isnan(pd.to_numeric(df.iloc[0, 0], errors="coerce")):
        df = df.iloc[1:].reset_index(drop=True)
    df = df.apply(pd.to_numeric, errors="raise")
    assert df.shape == (768, 9), f"expected 768x9 Pima file, got {df.shape}"
    X, y = df.iloc[:, :-1].values, df.iloc[:, -1].values.astype(int)
    assert set(np.unique(y)) == {0, 1}
    X_train, X_test, y_train, y_test = _standardize_split(X.astype(np.float64), y)
    names = ["pregnancies", "glucose", "blood_pressure", "skin_thickness", "insulin", "bmi", "pedigree", "age"]
    return X_train, X_test, y_train, y_test, names, ["no_diabetes", "diabetes"]


def load_vehicle(csv_path=None):
    """Statlog Vehicle Silhouettes: 846 x 18 numeric features, 4 classes (212/217/218/199); CSV with header, label column 'target'."""
    df = pd.read_csv(csv_path or DATA_DIR / "data_vehicle.csv")
    assert df.shape == (846, 19), f"expected 846x19 Vehicle file, got {df.shape}"
    assert not df.isna().any().any()
    le = LabelEncoder(); y = le.fit_transform(df["target"].values)
    X = df.drop(columns="target").values.astype(np.float64)
    X_train, X_test, y_train, y_test = _standardize_split(X, y)
    return X_train, X_test, y_train, y_test, list(df.drop(columns="target").columns), [str(c) for c in le.classes_]


def load_ionosphere(csv_path=None):
    """UCI Ionosphere: 351 x 34 numeric features, classes g=225 / b=126; headerless `ionosphere.data`, label last.
    Feature 2 is constant (all zeros) and stays a zero column after scaling."""
    df = pd.read_csv(csv_path or DATA_DIR / "data_ionosphere.csv", header=None)
    assert df.shape == (351, 35), f"expected 351x35 Ionosphere file, got {df.shape}"
    X = df.iloc[:, :-1].apply(pd.to_numeric, errors="raise").values
    le = LabelEncoder(); y = le.fit_transform(df.iloc[:, -1].astype(str).str.strip())
    assert sorted(np.bincount(y).tolist()) == [126, 225]
    X_train, X_test, y_train, y_test = _standardize_split(X.astype(np.float64), y)
    return X_train, X_test, y_train, y_test, [f"f{i}" for i in range(34)], [str(c) for c in le.classes_]


def load_spambase(csv_path=None):
    """UCI Spambase: 4601 x 57 numeric features, spam=1813 / not spam=2788; headerless `spambase.data`, label last.
    Only z-scoring (no log transform of the heavy-tailed capital-run-length features)."""
    df = pd.read_csv(csv_path or DATA_DIR / "data_spambase.csv", header=None)
    assert df.shape == (4601, 58), f"expected 4601x58 Spambase file, got {df.shape}"
    X = df.iloc[:, :-1].apply(pd.to_numeric, errors="raise").values
    y = df.iloc[:, -1].values.astype(int)
    assert sorted(np.bincount(y).tolist()) == [1813, 2788]
    X_train, X_test, y_train, y_test = _standardize_split(X.astype(np.float64), y)
    return X_train, X_test, y_train, y_test, [f"f{i}" for i in range(57)], ["not_spam", "spam"]


_EXT = {"digits": load_digits, "pima": load_pima, "vehicle": load_vehicle, "ionosphere": load_ionosphere, "spambase": load_spambase}
HELD_OUT = ["pima", "vehicle", "ionosphere", "spambase"]          # never used while developing the method


def get_loaders_ext(dataset_name: str, batch_size: int = cfg.BATCH_SIZE, num_workers: int = 0):
    if dataset_name in _EXT:
        return _loaders_from_split(*_EXT[dataset_name](), batch_size, num_workers)
    return _repo_get_loaders(dataset_name, batch_size, num_workers)


def hidden_dims_for(dataset_name: str):
    return EXT_HIDDEN_DIMS.get(dataset_name) or cfg.DATASET_HIDDEN_DIMS[dataset_name]
