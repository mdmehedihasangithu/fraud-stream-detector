"""Canonical column names shared by every loader, model, and metric.

Each public dataset uses its own column names. The loaders in ``data.py``
rename them to this schema so the rest of the package never needs to know
which dataset it is working on.
"""

TIME = "event_time"        # seconds since the start of the dataset (float)
AMOUNT = "amount"          # transaction amount in US dollars (float)
LABEL = "is_fraud"         # 1 = fraud, 0 = legitimate (int)
TRANSACTION_ID = "transaction_id"

REQUIRED_COLUMNS = (TRANSACTION_ID, TIME, AMOUNT, LABEL)
