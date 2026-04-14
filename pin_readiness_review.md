# What Changed

- Root clutter was demoted out of the recruiter-facing surface:
  - `final submissions/` -> [`docs/academic_archive/final_submissions/`](docs/academic_archive/final_submissions/)
  - `figures/` -> [`docs/academic_archive/original_figures/`](docs/academic_archive/original_figures/)
  - `experiment_results_full_runs/` -> [`docs/academic_archive/experiment_results_full_runs/`](docs/academic_archive/experiment_results_full_runs/)
- Internal portfolio-process and validation markdown files were moved under [`docs/internal_review/`](docs/internal_review/).
- [`README.md`](README.md) was tightened so it:
  - no longer foregrounds internal polish files,
  - reflects the cleaned repo structure,
  - adds a small truthful artifact-flow diagram for the supported path,
  - keeps supported vs archival vs internal-review boundaries explicit.

# Final Root Assessment

Yes. The root now looks curated.

What remains visible at the top level is mostly what should remain visible:
- `README.md`, `LICENSE`, `requirements.txt`
- `scripts/`, `src/`, `tests/`, `results/`, `assets/`, `docs/`
- `final_run_scripts/`, kept intentionally for research orientation
- `hard_floor_settings.csv`, still visible as a small research/config artifact

The root no longer reads like a course-submission dump or a polishing workspace.

# Supported vs Archival Assessment

The boundary is now clear.

- Supported:
  - install dependencies
  - build `results/experiment_summary.csv`
  - generate figures into `assets/figures/`
  - validate with `scripts/smoke_run.py` and `tests/test_summary_pipeline.py`
- Archival:
  - historical report materials and legacy artifacts under `docs/academic_archive/`
  - raw pruning scripts in `final_run_scripts/`
- Internal review:
  - portfolio-process and validation notes under `docs/internal_review/`

Remaining ambiguity is low. The only visible non-supported artifact at the root is `final_run_scripts/`, and that is explicitly documented as archival/orientation only.

# Pin Decision

Pin now

# Justification

This repo now has the right public shape for a pinned research-grade MLE portfolio artifact. The root is clean, the README is recruiter-readable, the supported path is narrow but credible, CI and smoke/tests back it up, and the canonical README-facing metrics are reconciled to the archived final report. The repo still is not a full experiment-rerun package, but it no longer needs to be one to carry strong MLE signal.

# Remaining Nice-to-Haves

1. Move `hard_floor_settings.csv` into a small `configs/` directory if you want the root to be even cleaner.
2. Add one concise architecture or pruning-workflow sketch for the archival code path, separate from the reporting-path artifact flow already shown.
3. Add one short note in `docs/academic_archive/` describing the relationship between original report artifacts and the supported reporting path.
4. If useful later, add one more lightweight test around figure contents or row ordering, but this should not block pinning.
