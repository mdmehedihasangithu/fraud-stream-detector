"""Streaming scorer: online learners (River) scored one transaction at a time.

In production the label for a transaction (fraud or not) arrives days later,
after a chargeback. ``run_stream`` should therefore support a label delay:
the model learns from a transaction only ``label_delay`` events after scoring
it. Document the delay you use.

Milestone: weeks 5-8 (streaming model and latency benchmark).
"""
from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass, field


@dataclass
class StreamResult:
    """Output of ``run_stream``. All lists have one entry per transaction."""

    scores: list[float] = field(default_factory=list)
    latencies_ms: list[float] = field(default_factory=list)
    over_budget: list[bool] = field(default_factory=list)


class StreamScorer:
    """Wraps a River classifier (for example ``river.forest.ARFClassifier`` or
    ``river.linear_model.LogisticRegression`` in a scaling pipeline).

    Parameters
    ----------
    model : str
        Name of the River model to build: "logreg" or "arf". Add more as you
        compare them.
    """

    def __init__(self, model: str = "logreg", random_state: int = 0) -> None:
        self.model_name = model
        self.random_state = random_state
        self.model_ = None

    def score_one(self, x: Mapping[str, float]) -> float:
        """Fraud probability for one transaction (a dict of feature -> value).
        Must return a float in [0, 1], including before any learning."""
        raise NotImplementedError("StreamScorer.score_one")

    def learn_one(self, x: Mapping[str, float], y: int) -> None:
        """Update the model with one labeled transaction."""
        raise NotImplementedError("StreamScorer.learn_one")


def run_stream(scorer: StreamScorer, stream: Iterable[tuple[Mapping[str, float], int]],
               budget_ms: float = 50.0, label_delay: int = 0) -> StreamResult:
    """Score every transaction in order, timing each ``score_one`` call with
    ``time.perf_counter``, then learn from its label ``label_delay`` events
    later. Mark ``over_budget`` when scoring took longer than ``budget_ms``.
    """
    raise NotImplementedError("run_stream")
