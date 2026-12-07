"""Evaluation metrics named in the project plan.

- Precision-recall AUC (better than ROC AUC when fraud is under 1% of rows).
- Recall at a fixed false-positive rate (what an operations team can afford).
- Cost-weighted loss: missed fraud costs the transaction amount; a false alarm
  costs a fixed review cost.
- p95 scoring latency in milliseconds.

Milestones: weeks 1-4 (PR-AUC, recall at FPR, cost) and 5-8 (latency).
"""
from __future__ import annotations

from collections.abc import Sequence

import numpy as np


def pr_auc(y_true: Sequence[int], scores: Sequence[float]) -> float:
    """Area under the precision-recall curve (average precision)."""
    raise NotImplementedError("pr_auc")


def recall_at_fpr(y_true: Sequence[int], scores: Sequence[float],
                  max_fpr: float = 0.01) -> float:
    """Highest recall reachable with a threshold whose false-positive rate is
    at most ``max_fpr``. Return 0.0 if no threshold satisfies the limit."""
    raise NotImplementedError("recall_at_fpr")


def expected_cost(y_true: Sequence[int], y_pred: Sequence[int],
                  amounts: Sequence[float], review_cost: float = 5.0) -> float:
    """Total cost of a set of decisions.

    - false negative (fraud not flagged): cost = the transaction amount
    - false positive (legitimate flagged): cost = ``review_cost``
    - true positive: cost = ``review_cost`` (it still has to be reviewed)
    - true negative: cost = 0
    """
    raise NotImplementedError("expected_cost")


def latency_percentile(latencies_ms: Sequence[float], q: float = 95.0) -> float:
    """The ``q``-th percentile of per-transaction scoring latency, in ms."""
    raise NotImplementedError("latency_percentile")


def _as_arrays(*xs) -> list[np.ndarray]:
    """Helper: convert inputs to 1-D numpy arrays of equal length."""
    arrays = [np.asarray(x).ravel() for x in xs]
    if len({len(a) for a in arrays}) > 1:
        raise ValueError("inputs must have the same length")
    return arrays
