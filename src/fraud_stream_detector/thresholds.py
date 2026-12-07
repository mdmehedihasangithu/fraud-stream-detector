"""Cost-sensitive decision thresholds.

A model outputs a fraud score; the business needs a yes/no decision. The
threshold that maximizes accuracy is rarely the one that minimizes cost,
because a missed $2,000 fraud costs far more than one analyst review.

Milestone: weeks 9-12.
"""
from __future__ import annotations

from collections.abc import Sequence


def cost_optimal_threshold(y_true: Sequence[int], scores: Sequence[float],
                           amounts: Sequence[float], review_cost: float = 5.0) -> float:
    """Return the score threshold that minimizes ``metrics.expected_cost`` on
    the given (validation) data, where a transaction is flagged when
    ``score >= threshold``.

    Search over the distinct score values. Choose the threshold on validation
    data and report cost on test data, never on the same rows.
    """
    raise NotImplementedError("cost_optimal_threshold")
