# Supported Path

Exact install commands used for the fresh-environment check:

```bash
python3 -m venv /tmp/featuremap_pruning_stage4_venv
source /tmp/featuremap_pruning_stage4_venv/bin/activate
pip install -r requirements.txt
```

Exact summary-generation command:

```bash
python scripts/build_canonical_summary.py --input-dir results/canonical_summaries --output-csv results/experiment_summary.csv
```

Exact figure-generation command:

```bash
python scripts/make_figures.py --input-csv results/experiment_summary.csv --output-dir assets/figures
```

Exact smoke-test command:

```bash
python scripts/smoke_run.py
```

Exact pytest command:

```bash
pytest -q tests/test_summary_pipeline.py
```

# What Was Fixed

- Dependency spec:
  - `requirements.txt` now contains only what the supported reporting path and tests need: `matplotlib` and `pytest`.
  - It no longer implies support for the archival pruning scripts.

- CSV schema/path alignment:
  - `scripts/build_canonical_summary.py` now reads tracked JSON summaries from `results/canonical_summaries/`.
  - It writes one canonical report-facing CSV to `results/experiment_summary.csv`.
  - For the six publication runs, it reconciles README-facing canonical metrics to the archived final report values so the supported CSV does not mix JSON-local compression numbers with report-level results.
  - `scripts/make_figures.py`, `scripts/smoke_run.py`, and `tests/test_summary_pipeline.py` all use that same CSV path and schema.

- Figure-generation fixes:
  - `scripts/make_figures.py` now generates the supported PNG outputs directly from `results/experiment_summary.csv`.
  - It no longer depends on missing legacy files like `experiment_summary_v2.csv`.
  - It uses repo-relative defaults and no Colab/notebook behavior.

- Smoke/test coverage changes:
  - `scripts/smoke_run.py` now validates the real supported path end to end: build CSV, generate figures, verify expected outputs.
  - `tests/test_summary_pipeline.py` now checks both CSV generation and figure generation in temporary output locations.

- Removed broken assumptions:
  - No hidden dependence on `summary_scripts/make_tables_and_figures.py`.
  - No hidden dependence on the archived CSV under `docs/academic_archive/`.
  - No Colab-specific paths or notebook shell syntax in the supported scripts.

# What Was Validated

- Fresh environment install result:
  - Fresh venv creation succeeded.
  - `pip install -r requirements.txt` succeeded in that venv after allowing networked package install.

- Summary generation result:
  - `python scripts/build_canonical_summary.py --input-dir results/canonical_summaries --output-csv results/experiment_summary.csv`
  - Passed.
  - Wrote a 6-row canonical CSV to `results/experiment_summary.csv`.

- Figure generation result:
  - `python scripts/make_figures.py --input-csv results/experiment_summary.csv --output-dir assets/figures`
  - Passed.
  - Wrote:
    - `assets/figures/fig_overall_acc.png`
    - `assets/figures/fig_params_vs_speedup.png`
    - `assets/figures/fig_mac_ratio_vs_speedup.png`
    - `assets/figures/fig_per_class_delta_all.png`

- Smoke command result:
  - `python scripts/smoke_run.py`
  - Passed.
  - Verified end-to-end supported-path behavior in a temporary output directory.

- Test result:
  - `pytest -q tests/test_summary_pipeline.py`
  - Passed.
  - Result: `2 passed`

# Remaining Limitations

- Still archival:
  - `final_run_scripts/` remains archival/orientation material, not part of the supported execution surface.
  - The old `summary_scripts/` folder has been demoted to `docs/academic_archive/legacy_summary_scripts/` and is no longer part of the main repo surface.
  - `docs/academic_archive/` remains historical context only.

- Intentionally not promised:
  - Full rerun of the expensive pruning experiments.
  - Making the large Colab-export pruning scripts runnable.
  - Full pruning-framework modularization.
  - Cleanup/removal of every legacy folder in this stage.

- Deferred to later stages:
  - Further root cleanup of remaining historical folders after the supported path is clearly dominant.
  - Any deeper pruning-code refactor beyond reporting-path stability.

- Important caveat:
  - The tracked JSON summaries are still the main artifact input for the supported path.
  - Some JSON-local compression metrics do not match the final archived report for three canonical CelebA runs, so the supported builder now reconciles the six canonical publication rows to the final report-level values instead of surfacing mixed numbers.
