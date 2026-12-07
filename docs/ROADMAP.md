# Roadmap to v0.1

Project A, tool A1. Work begins **December 2026**. Every function below
currently raises `NotImplementedError`, and its tests are skipped until you
implement it; once implemented, the tests run and must pass.

## Before you start
- [x] GitHub repository created and this starter kit pushed as the first
      commit.
- [ ] Add your ORCID iD to CITATION.cff.
- [ ] Create a virtual environment, install `requirements.txt`, and confirm
      `pytest` runs. If pip reports a version conflict, adjust the pins and
      note the change in CHANGELOG.md.
- [ ] Connect the repository to Zenodo (zenodo.org → GitHub → enable this
      repo) so each GitHub release gets a DOI.

## Weeks 1–4: data pipeline and baseline
- [ ] `data.load_ulb_creditcard`, `data.load_paysim`, `data.load_ieee_cis`
- [ ] `data.time_split`
- [ ] `metrics.pr_auc`, `metrics.recall_at_fpr`, `metrics.expected_cost`
- [ ] `baseline.BatchBaseline` (compare the three imbalance options)
- [ ] Notebook `01_baseline.ipynb`; baseline table saved to `results/`

## Weeks 5–8: streaming model and latency benchmark
- [ ] `streaming.StreamScorer` (at least two River models)
- [ ] `streaming.run_stream` with label delay
- [ ] `metrics.latency_percentile`
- [ ] Notebook `02_streaming_latency.ipynb`; latency table saved to `results/`

## Weeks 9–12: thresholds, tests, release
- [ ] `thresholds.cost_optimal_threshold`
- [ ] Fill the Results table in README.md from `results/`
- [ ] Complete `docs/methods.md`, including what did not work
- [ ] Update CHANGELOG.md, set `version` in pyproject.toml and CITATION.cff
      to 0.1.0, and publish GitHub release `v0.1.0` (Zenodo mints the DOI)
- [ ] Add the DOI to CITATION.cff and README.md
- [ ] Short methods write-up or preprint that cites the repository and DOI

## Ground rules
- Commit your own work as you go; never backdate commits or releases.
- Public or synthetic data only; never commit data files.
- Report results honestly, including limitations and negative results.
