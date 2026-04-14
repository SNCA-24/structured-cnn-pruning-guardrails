# Stage 3 Progress

## What Changed
- Created the new target directories:
  - `scripts/`
  - `src/reporting/`
  - `tests/`
  - `assets/figures/`
  - `results/canonical_summaries/`
  - `docs/academic_archive/`
- Added root hygiene files:
  - `README.md` scaffold
  - `.gitignore`
  - `LICENSE`
  - `requirements.txt`
- Added transitional reporting-path files:
  - `scripts/build_canonical_summary.py`
  - `scripts/make_figures.py`
  - `scripts/smoke_run.py`
  - `src/reporting/__init__.py`
  - `tests/test_summary_pipeline.py`
- Generated `results/experiment_summary.csv` through the new transitional summary-builder wrapper.

## What Was Copied vs Left In Place
- Copied canonical summary artifacts from `experiment_results_full_runs/canonical_summaries/` to `results/canonical_summaries/`.
- Copied showcase figures from `figures/` to `assets/figures/`.
- Copied report materials from `final submissions/` to `docs/academic_archive/`.
- Left the original source locations in place:
  - `experiment_results_full_runs/`
  - `figures/`
  - `final submissions/`
  - `summary_scripts/`
  - `final_run_scripts/`

## Cleanup Performed
- Removed `.DS_Store` files from the workspace.
- Kept `hard_floor_settings.csv` unchanged at root because it was not needed for this stage.

## What Was Validated
- `python3 scripts/build_canonical_summary.py` completed successfully and wrote `results/experiment_summary.csv`.
- `python3 scripts/smoke_run.py` passed.
- `python3 -m py_compile scripts/build_canonical_summary.py scripts/make_figures.py scripts/smoke_run.py tests/test_summary_pipeline.py` passed.
- `python3 -m pytest tests/test_summary_pipeline.py -q` passed.

## What Was Intentionally Deferred
- Full README rewrite.
- Full reporting-path reproducibility.
- Figure regeneration from the new CSV contract.
- Refactoring or archiving `final_run_scripts/`.
- Removing the legacy `summary_scripts/` folder.
- Removing original artifact folders after copy validation.

## Assumptions Made
- Used an MIT license as the default portfolio-safe license because none was present.
- Kept the new summary builder transitional and low risk by wrapping the existing aggregation script instead of refactoring reporting logic early.
- Left `results/experiment_summary.csv` to be generated through the new wrapper rather than copying the legacy archival CSV into the new supported location.
- Left the new figure entrypoint as an explicit Stage 3 placeholder because the old figure-generation path still has schema/path drift and should be fixed in Stage 4, not papered over here.

## New Top-Level Tree
```text
.
├── README.md
├── LICENSE
├── .gitignore
├── requirements.txt
├── scripts/
├── src/
├── tests/
├── assets/
├── results/
│   └── experiment_summary.csv
├── docs/
├── final_run_scripts/
├── experiment_results_full_runs/
├── figures/
├── final submissions/
├── summary_scripts/
├── hard_floor_settings.csv
├── featuremap_pruning_repo_polish_audit.md
├── featuremap_pruning_polish_plan.md
└── featuremap_pruning_repo_polish_progress.md
```

## Remove Later After Validation
- Original `figures/` after the new reporting path can regenerate figures into `assets/figures/`.
- Original `experiment_results_full_runs/canonical_summaries/` after the new results path is validated.
- Original `final submissions/` after the archived copies and supported-path replacements are confirmed.
- Legacy `summary_scripts/` after the replacement scripts fully own the reporting path.
- `final_run_scripts/` should only be demoted later, after the supported path is working and documented.
