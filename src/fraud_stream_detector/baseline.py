"""Batch baseline: gradient-boosted trees (LightGBM).

This is the reference model the streaming learners are compared against. It
is trained once on the training window and never updated.

Milestone: weeks 1-4.
"""
from __future__ import annotations

import pandas as pd


class BatchBaseline:
    """LightGBM classifier with class-imbalance handling.

    Parameters
    ----------
    imbalance : {"none", "class_weight", "undersample"}
        How to handle the rare fraud class. Compare all three and report the
        results in docs/methods.md.
    random_state : int
        Seed, so results can be reproduced.
    **lgbm_params
        Passed through to ``lightgbm.LGBMClassifier``.
    """

    def __init__(self, imbalance: str = "class_weight", random_state: int = 0,
                 **lgbm_params) -> None:
        self.imbalance = imbalance
        self.random_state = random_state
        self.lgbm_params = lgbm_params
        self.model_ = None
        self.feature_names_: list[str] | None = None

    def fit(self, X: pd.DataFrame, y: pd.Series) -> "BatchBaseline":
        """Train on the training window. Import lightgbm inside this method so
        the package can be imported without it."""
        raise NotImplementedError("BatchBaseline.fit")

    def predict_proba(self, X: pd.DataFrame):
        """Return a 1-D array of fraud probabilities, one per row."""
        raise NotImplementedError("BatchBaseline.predict_proba")
