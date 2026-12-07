# fraud-stream-detector

**Real-time payment fraud scoring within a fixed latency budget.**

![tests](https://github.com/mdmehedihasangithu/fraud-stream-detector/actions/workflows/tests.yml/badge.svg)
License: Apache-2.0 · Status: in development (pre-release)

## Problem

Card and mobile payments in the United States are approved in well under a
second, so a fraud model must score each transaction as it arrives, within a
strict latency budget, while fraud makes up less than 1% of traffic. Models
that look accurate on shuffled offline data often degrade when they meet
real, time-ordered traffic and delayed fraud labels.

This tool compares a gradient-boosted batch baseline with online learners
that update as labeled transactions arrive, and reports what a payments
operations team actually needs: recall at a fixed false-positive rate,
cost-weighted loss, and p95 scoring latency.

It is part of an open-source program on secure, explainable AI for real-time
risk detection in U.S. financial and healthcare information systems, and
builds on:

> Hasan, M. M., & Fardous, M. (2022). Advanced computing-enabled secure
> financial information systems for real-time fraud detection in US digital
> payments: A quantitative analysis. *American Journal of Advanced Technology
> and Engineering Solutions, 2*(02), 97–133.

## Installation

```bash
git clone https://github.com/mdmehedihasangithu/fraud-stream-detector.git
cd fraud-stream-detector
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt -r requirements-dev.txt
pip install -e .
pytest
```

Requires Python 3.12 or later.

## Quick start (planned API for v0.1)

```python
from fraud_stream_detector import data, metrics
from fraud_stream_detector.baseline import BatchBaseline
from fraud_stream_detector.streaming import StreamScorer, run_stream

df = data.load_ulb_creditcard("data/creditcard.csv")
train, valid, test = data.time_split(df)

features = [f"V{i}" for i in range(1, 29)] + ["amount"]
baseline = BatchBaseline().fit(train[features], train["is_fraud"])
scores = baseline.predict_proba(test[features])
print("PR-AUC:", metrics.pr_auc(test["is_fraud"], scores))
print("Recall at 1% FPR:", metrics.recall_at_fpr(test["is_fraud"], scores, 0.01))

stream = ((row[features].to_dict(), row["is_fraud"]) for _, row in test.iterrows())
result = run_stream(StreamScorer("arf"), stream, budget_ms=50, label_delay=1000)
print("p95 latency (ms):", metrics.latency_percentile(result.latencies_ms, 95))
```

## Datasets

Only public or synthetic data is used. Nothing is redistributed in this
repository; see [data/README.md](data/README.md) for download links and
licenses.

| Dataset | Rows | Fraud rate | Notes |
|---|---|---|---|
| Credit Card Fraud Detection (ULB) | 284,807 | 0.17% | PCA-transformed features |
| PaySim synthetic mobile money | ~6.4 million | ~0.13% | Simulated from real logs |
| IEEE-CIS Fraud Detection | ~590,000 | ~3.5% | Rich raw features; competition license |

## Evaluation

| Metric | Why it matters |
|---|---|
| Precision-recall AUC | Informative when fraud is rare |
| Recall at 1% false-positive rate | Fraud caught at a review volume a team can handle |
| Cost-weighted loss | Missed fraud costs the amount; each alert costs a review |
| p95 scoring latency (ms) | Whether the model fits inside the authorization window |

All splits are by time (train on earlier transactions, test on later ones).

## Results

No results yet. This table will be filled from `results/` once experiments
are run, with the commit and random seed used for each row.

| Dataset | Model | PR-AUC | Recall @ 1% FPR | Cost per 1,000 txns | p95 latency (ms) |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

## Limitations

- Public fraud datasets are old, anonymized, or simulated; results may not
  transfer to a specific institution's traffic.
- Latency is measured on a single machine in Python, not inside a production
  payment switch.
- Label delay is simulated; real chargeback delays vary by network and
  merchant.

## Responsible use

This is research software for decision support, not an automated
decline system. Flagged transactions should be reviewed by people, and the
model should be checked for drift (see the companion tool
`fraud-drift-monitor`) and for unequal error rates before any deployment.

## How to cite

Use the "Cite this repository" button on GitHub, which reads
[CITATION.cff](CITATION.cff). Each release is archived on Zenodo with a DOI.

## License

Apache License 2.0. See [LICENSE](LICENSE).
