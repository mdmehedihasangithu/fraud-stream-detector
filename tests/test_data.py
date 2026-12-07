import numpy as np
import pandas as pd

from fraud_stream_detector import data, schema


def _toy_ulb(tmp_path):
    rng = np.random.default_rng(0)
    n = 50
    frame = pd.DataFrame({"Time": np.sort(rng.uniform(0, 1000, n))})
    for i in range(1, 29):
        frame[f"V{i}"] = rng.normal(size=n)
    frame["Amount"] = rng.uniform(1, 500, n).round(2)
    frame["Class"] = (rng.uniform(size=n) < 0.1).astype(int)
    path = tmp_path / "creditcard.csv"
    frame.to_csv(path, index=False)
    return path, frame


def test_ulb_loader_maps_to_schema(tmp_path):
    path, raw = _toy_ulb(tmp_path)
    df = data.load_ulb_creditcard(path)
    for col in schema.REQUIRED_COLUMNS:
        assert col in df.columns
    assert len(df) == len(raw)
    assert df[schema.LABEL].sum() == raw["Class"].sum()
    assert df[schema.TIME].is_monotonic_increasing


def test_time_split_never_leaks_future_rows():
    df = pd.DataFrame({
        schema.TRANSACTION_ID: range(100),
        schema.TIME: np.random.default_rng(1).permutation(100).astype(float),
        schema.AMOUNT: 1.0,
        schema.LABEL: 0,
    })
    train, valid, test = data.time_split(df, train_frac=0.6, valid_frac=0.2)
    assert len(train) + len(valid) + len(test) == len(df)
    assert train[schema.TIME].max() < valid[schema.TIME].min()
    assert valid[schema.TIME].max() < test[schema.TIME].min()
