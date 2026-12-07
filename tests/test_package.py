import fraud_stream_detector
from fraud_stream_detector import schema


def test_version_is_set():
    assert fraud_stream_detector.__version__


def test_schema_has_required_columns():
    assert set(schema.REQUIRED_COLUMNS) == {
        schema.TRANSACTION_ID, schema.TIME, schema.AMOUNT, schema.LABEL
    }
