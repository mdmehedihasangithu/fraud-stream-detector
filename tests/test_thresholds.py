from fraud_stream_detector import metrics
from fraud_stream_detector.thresholds import cost_optimal_threshold


def test_threshold_minimizes_cost():
    y = [0, 0, 0, 1, 1]
    s = [0.1, 0.2, 0.6, 0.5, 0.9]
    amounts = [20.0, 20.0, 20.0, 500.0, 800.0]
    t = cost_optimal_threshold(y, s, amounts, review_cost=5.0)
    chosen = metrics.expected_cost(y, [int(v >= t) for v in s], amounts, 5.0)
    for candidate in s:
        other = metrics.expected_cost(y, [int(v >= candidate) for v in s], amounts, 5.0)
        assert chosen <= other


def test_expensive_fraud_lowers_threshold():
    # Missing the 0.5-score fraud costs $500, more than one $5 review,
    # so the threshold must be at or below 0.5.
    y = [0, 0, 0, 1, 1]
    s = [0.1, 0.2, 0.6, 0.5, 0.9]
    amounts = [20.0, 20.0, 20.0, 500.0, 800.0]
    assert cost_optimal_threshold(y, s, amounts, review_cost=5.0) <= 0.5
