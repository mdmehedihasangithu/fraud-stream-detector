import numpy as np
import pandas as pd
import pytest

from fraud_stream_detector.baseline import BatchBaseline
from fraud_stream_detector.streaming import StreamScorer, run_stream


def _separable(n=400, seed=0):
    rng = np.random.default_rng(seed)
    y = (rng.uniform(size=n) < 0.1).astype(int)
    X = pd.DataFrame({"f1": rng.normal(size=n) + 3 * y, "f2": rng.normal(size=n)})
    return X, pd.Series(y)


def test_baseline_learns_a_separable_problem():
    pytest.importorskip("lightgbm")
    X, y = _separable()
    model = BatchBaseline(random_state=0).fit(X, y)
    proba = np.asarray(model.predict_proba(X))
    assert proba.shape == (len(X),)
    assert proba[y == 1].mean() > proba[y == 0].mean()


def test_stream_scorer_returns_probability_before_learning():
    pytest.importorskip("river")
    score = StreamScorer("logreg").score_one({"f1": 0.5, "f2": -1.0})
    assert 0.0 <= score <= 1.0


def test_run_stream_records_one_latency_per_event():
    pytest.importorskip("river")
    X, y = _separable(n=200)
    stream = ((row._asdict(), int(label)) for row, label in
              zip(X.itertuples(index=False), y))
    result = run_stream(StreamScorer("logreg"), stream, budget_ms=50.0, label_delay=10)
    assert len(result.scores) == len(result.latencies_ms) == len(result.over_budget) == 200
    assert all(lat >= 0 for lat in result.latencies_ms)
