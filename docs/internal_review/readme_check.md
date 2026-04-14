# README Check

## Commands Verified Against `repro_check.md`
- Install path reflected in README:
  - `python3 -m venv .venv`
  - `source .venv/bin/activate`
  - `pip install -r requirements.txt`
- Summary generation:
  - `python scripts/build_canonical_summary.py --input-dir results/canonical_summaries --output-csv results/experiment_summary.csv`
- Figure generation:
  - `python scripts/make_figures.py --input-csv results/experiment_summary.csv --output-dir assets/figures`
- Smoke validation:
  - `python scripts/smoke_run.py`
- Pytest:
  - `pytest -q tests/test_summary_pipeline.py`

These match the supported-path commands recorded in `repro_check.md`.

## Figures Referenced
- `assets/figures/fig_overall_acc.png`
- `assets/figures/fig_params_vs_speedup.png`
- `assets/figures/fig_mac_ratio_vs_speedup.png`
- `assets/figures/fig_per_class_delta_all.png`

All four exist under `assets/figures/`.

## Key Metrics Surfaced
- Global 5-CNN on CelebA:
  - `70.1%` parameter reduction
  - `1.28x` latency speedup
  - `1.99 pp` overall drop
  - `4.20 pp` max per-class drop
- Global 5-CNN on CIFAR10:
  - `2.05x` latency speedup
  - `1.20 pp` overall drop
  - `2.70 pp` max per-class drop
- Global VGG16-BN on CelebA:
  - `45.6%` parameter reduction
  - `1.21x` latency speedup
  - `0.72` conv MAC ratio
- Local HC on CelebA:
  - `30.5%` to `46.0%` parameter reduction
  - about `1.03x` to `1.04x` latency speedup

These are all sourced from `results/experiment_summary.csv`.

## Claims Intentionally Left Out
- No claim that the repo supports full rerun of all pruning experiments.
- No claim that `final_run_scripts/` is runnable or supported.
- No claim that the archived submission CSV by itself is canonical.
- No claim about Docker or full framework modularization.
- No architecture diagram or workflow diagram was added because none was safely supported by tracked assets.

## Remaining README Weaknesses
- The pruning implementation itself is still represented mainly by archival large scripts rather than a cleaned module layout.
- There is still no architecture diagram or concise code-level workflow graphic.
- The README now passes the landing-page test better, but the repo still depends on later cleanup stages to fully retire legacy folders from the main surface.
- The supported reporting path now reconciles publication-facing metrics to the final archived report, so the repo still carries a small amount of explicit canonical override logic.
