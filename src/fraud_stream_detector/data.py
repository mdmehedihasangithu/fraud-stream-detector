"""Dataset loaders and time-ordered splits.

Every loader returns a ``pandas.DataFrame`` that contains the columns in
``schema.REQUIRED_COLUMNS`` plus the dataset's own feature columns, sorted by
``schema.TIME``. Download instructions for each dataset are in
``data/README.md``; the files themselves are never committed.

Milestone: weeks 1-4 (data pipeline and baseline).
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd


def load_ulb_creditcard(path: str | Path) -> pd.DataFrame:
    """Load the ULB Credit Card Fraud Detection file (``creditcard.csv``).

    Source columns: ``Time``, ``V1``..``V28``, ``Amount``, ``Class``.
    Map ``Time`` -> TIME, ``Amount`` -> AMOUNT, ``Class`` -> LABEL, and create
    TRANSACTION_ID from the row number. Keep ``V1``..``V28`` as features.
    """
    raise NotImplementedError("load_ulb_creditcard")


def load_paysim(path: str | Path) -> pd.DataFrame:
    """Load the PaySim synthetic mobile-money file.

    Source columns include ``step`` (1 step = 1 hour), ``type``, ``amount``,
    ``oldbalanceOrg``, ``newbalanceOrig``, ``oldbalanceDest``,
    ``newbalanceDest``, ``isFraud``. Convert ``step`` to seconds for TIME.
    Decide (and document in docs/methods.md) how to handle ``isFlaggedFraud``
    and the account-name columns.
    """
    raise NotImplementedError("load_paysim")


def load_ieee_cis(transaction_path: str | Path,
                  identity_path: str | Path | None = None) -> pd.DataFrame:
    """Load IEEE-CIS Fraud Detection (``train_transaction.csv`` and optionally
    ``train_identity.csv``, joined on ``TransactionID``).

    Map ``TransactionDT`` -> TIME, ``TransactionAmt`` -> AMOUNT,
    ``isFraud`` -> LABEL, ``TransactionID`` -> TRANSACTION_ID.
    """
    raise NotImplementedError("load_ieee_cis")


def time_split(df: pd.DataFrame, train_frac: float = 0.6,
               valid_frac: float = 0.2) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Split by time into train / validation / test, never shuffling.

    Every row in validation must be later than every row in train, and every
    row in test later than every row in validation. Random splits leak future
    information and overstate real-time performance.
    """
    raise NotImplementedError("time_split")
