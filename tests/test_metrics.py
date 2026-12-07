import pytest

from fraud_stream_detector import metrics


def test_pr_auc_perfect_ranking_is_one():
    assert metrics.pr_auc([0, 0, 1, 1], [0.1, 0.2, 0.8, 0.9]) == pytest.approx(1.0)


def test_pr_auc_is_between_zero_and_one():
    value = metrics.pr_auc([0, 1, 0, 1, 0], [0.9, 0.1, 0.5, 0.4, 0.3])
    assert 0.0 <= value <= 1.0


def test_recall_at_fpr_respects_limit():
    # 4 legitimate, 2 fraud. A threshold of 0.7 flags both frauds and one
    # legitimate (FPR 0.25); a threshold of 0.85 flags one fraud, no legitimate.
    y = [0, 0, 0, 0, 1, 1]
    s = [0.1, 0.2, 0.3, 0.8, 0.7, 0.9]
    assert metrics.recall_at_fpr(y, s, max_fpr=0.0) == pytest.approx(0.5)
    assert metrics.recall_at_fpr(y, s, max_fpr=0.25) == pytest.approx(1.0)


def test_expected_cost_counts_each_outcome():
    y_true = [1, 1, 0, 0]
    y_pred = [1, 0, 1, 0]      # TP, FN, FP, TN
    amounts = [100.0, 250.0, 40.0, 10.0]
    # TP: review 5, FN: amount 250, FP: review 5, TN: 0
    assert metrics.expected_cost(y_true, y_pred, amounts, review_cost=5.0) == pytest.approx(260.0)


def test_latency_percentile():
    latencies = list(range(1, 101))  # 1..100 ms
    assert metrics.latency_percentile(latencies, q=95) == pytest.approx(95.05)


def test_mismatched_lengths_raise():
    with pytest.raises(ValueError):
        metrics._as_arrays([1, 2], [1, 2, 3])
