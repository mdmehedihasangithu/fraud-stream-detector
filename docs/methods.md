# Method notes

Working notes on design decisions. Write down what you tried, what you chose,
and why, including approaches that did not work. These notes become the
methods section of the write-up.

## 1. Data preparation
- Download dates and file checksums for each dataset:
- Mapping of each dataset to the canonical schema (`schema.py`):
- Features dropped and why:
- Time split proportions and the date/time boundaries they produced:

## 2. Batch baseline (LightGBM)
- Imbalance handling compared (none / class weights / undersampling):
- Hyperparameters and how they were chosen (validation window only):

## 3. Streaming learners (River)
- Models compared:
- Label delay simulated, and why that value:
- Feature preprocessing that can run one event at a time:

## 4. Latency benchmark
- Hardware, OS, Python version:
- Warm-up procedure and number of events timed:
- Latency budget used and its justification:

## 5. Cost-sensitive thresholds
- Review cost assumed per alert, and source for that figure:
- Threshold chosen on validation, cost reported on test:

## 6. What did not work
-
