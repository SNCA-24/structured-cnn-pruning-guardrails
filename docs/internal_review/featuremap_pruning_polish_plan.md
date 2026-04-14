# Implementation Strategy
This stage should establish one credible supported path around reporting and reproducibility, not a full pruning-framework refactor. The work should prioritize a clean root, a recruiter-grade README, a small reporting package plus stable script entrypoints, and a working summary-to-figures pipeline backed by tracked canonical outputs; full modularization of the pruning codebase is explicitly out of scope for this stage.

# Files/Folders to Keep, Move, Archive, or Defer

## `final_run_scripts/`
- Classification: defer for now
- Keep during initial restructure because the repo still needs the original research execution surface visible for orientation.
- Do not make this the supported path.
- After the new reporting path works and passes smoke checks, demote it to `docs/academic_archive/original_run_scripts/`.

## `summary_scripts/`
- Classification: move to new location
- Replace with:
  - `scripts/build_canonical_summary.py`
  - `scripts/make_figures.py`
  - shared code in `src/reporting/`
- Remove the old folder only after the replacement commands are verified.

## `experiment_results_full_runs/`
- Classification: move to new location
- Move `canonical_summaries/` to `results/canonical_summaries/`.
- Treat these JSON and markdown outputs as tracked canonical research artifacts used by the supported path.
- Do not promise rerunning the original full experiments from this folder.

## `figures/`
- Classification: move to new location
- Move generated figures to `assets/figures/`.
- Regenerate them from the new supported scripts so this becomes a derived, reproducible output folder.

## `final submissions/`
- Classification: move to new location
- Move the paper PDF and LaTeX source into `docs/academic_archive/`.
- Replace the legacy `experiment_summary.csv` with a regenerated supported CSV at `results/experiment_summary.csv`.
- Keep the old CSV only as a migration oracle during implementation, then archive or remove it.

## Portfolio / review / meta files
- Classification: defer for now
- Files currently present:
  - `PORTFOLIO_CONTEXT.md`
  - `REPO_STANDARD.md`
  - `POLISH_WORKFLOW.md`
  - `MANUAL_REVIEW_CHECKLIST.md`
  - `github_portfolio_rubric.md`
  - `repo_scorecard_template.md`
  - `featuremap_pruning_repo_polish_audit.md`
- Keep them while polish work is in progress.
- They should not remain part of the final recruiter-facing main surface once the repo is ready to pin.

## `hard_floor_settings.csv`
- Classification: keep in main surface
- Keep at root for now unless README cleanup later justifies moving it to `results/`.
- It belongs to the technical research story and is not just portfolio meta clutter.

## `.DS_Store` files
- Classification: move to new location
- Remove from git and block with `.gitignore`.
- This is immediate repo hygiene, not archival work.

# Proposed Final Root Structure
Near-term target after Stage 3:

```text
featuremap_pruning/
├── README.md
├── LICENSE
├── .gitignore
├── requirements.txt
├── scripts/
│   ├── build_canonical_summary.py
│   ├── make_figures.py
│   └── smoke_run.py
├── src/
│   └── reporting/
├── tests/
│   └── test_summary_pipeline.py
├── assets/
│   └── figures/
├── results/
│   ├── canonical_summaries/
│   └── experiment_summary.csv
├── docs/
│   └── academic_archive/
└── final_run_scripts/   # temporary during transition; archive after supported path is verified
```

# Supported Path Plan
The supported path for this repo is reporting-first and artifact-backed.

## Supported steps
1. Install dependencies from `requirements.txt`.
2. Generate a canonical summary CSV from tracked JSON summaries in `results/canonical_summaries/`.
3. Generate key figures from that CSV into `assets/figures/`.
4. Run one smoke validation command that checks the supported reporting pipeline.

## Exact supported commands
```bash
python scripts/build_canonical_summary.py --input-dir results/canonical_summaries --output-csv results/experiment_summary.csv
python scripts/make_figures.py --input-csv results/experiment_summary.csv --output-dir assets/figures
python scripts/smoke_run.py
```

## What is supported
- Fresh-environment install for the reporting path.
- Regeneration of the canonical summary CSV from tracked JSON artifacts.
- Regeneration of the main figures from that CSV.
- One smoke validation path.

## What is archival only
- The paper PDF and LaTeX.
- The raw large Colab-export pruning scripts.
- Historical CSV outputs after the regenerated CSV is verified.

## What is intentionally not promised
- End-to-end rerun of all pruning experiments.
- Clean execution of the monolithic Colab-export scripts.
- Dataset download and retraining/pruning reproducibility in this stage.
- Full modularization of the pruning framework.

# README Plan

## `Title + One-Line Summary`
- State structured CNN pruning under explicit overall/per-class accuracy guard rails with deployment-aware evaluation.

## `Why This Repo Matters`
- Frame it as research-grade MLE work.
- Highlight PyTorch model surgery, constrained evaluation, compression/MAC/latency tradeoff analysis, and deployment-aware thinking.

## `Key Results`
- Surface 3-5 concrete outcomes from the canonical runs with actual numbers.

## `Supported Path`
- Show the exact install and run commands for the supported reporting pipeline.
- Make clear this is the repo’s supported reproducibility path.

## `Repo Map`
- Explain what lives in `scripts/`, `src/reporting/`, `results/`, `assets/`, `docs/academic_archive/`, and the temporary status of `final_run_scripts/`.

## `Method Overview`
- Explain Local HC vs Global pruning, the guard rails, and the evaluation metrics.

## `Results and Figures`
- Embed the strongest figures from `assets/figures/`.
- Point to the canonical CSV and tracked result artifacts.

## `Reproducibility and Scope`
- State clearly what is supported, what is archival, and what is not promised.

## `Limitations`
- Be explicit that the raw pruning code remains monolithic and the repo does not yet claim full rerun reproducibility.

## `Academic Archive`
- Link the archived paper/materials as historical context, not the main entry path.

# Reproducibility Plan
- Add `requirements.txt` for the supported reporting path only.
  - Include the minimum needed for supported commands and tests: `pandas`, `matplotlib`, `pytest`.
  - Do not imply this file supports the archival pruning scripts.

- Replace `summary_scripts/aggregate_summaries.py` with a clean builder entrypoint.
  - Move reusable parsing and aggregation logic into `src/reporting/`.
  - Expose a stable interface in `scripts/build_canonical_summary.py`.

- Replace `summary_scripts/make_tables_and_figures.py` with a clean figure entrypoint.
  - Accept explicit input/output arguments.
  - Stop depending on `experiment_summary_v2.csv`.

- Align CSV path and schema.
  - Standardize on `results/experiment_summary.csv`.
  - Use report-facing column names already seen in the legacy `final submissions/experiment_summary.csv`, such as:
    - `acc_before`
    - `acc_after`
    - `overall_drop_pp`
    - `max_class_drop_pp`
    - `params_removed_pct`
    - `mac_ratio_conv`
    - `latency_speedup`
    - `baseline_eval_s`
    - `post_eval_s`
    - `optimization_overhead_s`

- Remove notebook-only assumptions from supported scripts.
  - No Colab-specific paths.
  - No hidden hardcoded file expectations beyond standard repo-relative paths.
  - No dependence on missing CSVs or mismatched schemas.

- Use the legacy CSV only as a transition oracle.
  - Compare generated values against `final submissions/experiment_summary.csv` during implementation to catch migration errors.
  - After validation, the new CSV becomes canonical.

# Tests and CI Plan
Keep engineering proof minimal and meaningful.

## Tests
- Add `tests/test_summary_pipeline.py`.
- Verify:
  - the builder creates a 6-row CSV from `results/canonical_summaries/`
  - required columns exist
  - key numeric fields are parseable

## Figure smoke coverage
- Verify `scripts/make_figures.py` can generate the expected figure filenames from the generated CSV in a temporary output directory.

## Smoke command
- Add `scripts/smoke_run.py`.
- This should run the supported reporting pipeline in a temporary output location and exit nonzero on failure.

## CI
- Add one lightweight GitHub Action.
- Use one Python version.
- Install `requirements.txt`.
- Run:
  - `python scripts/smoke_run.py`
  - `pytest -q`
- Do not add a broad test matrix or heavy lint suite at this stage.

# Risks / Breaking Changes
- Moving files too early can break references in current summary scripts and paper assets.
- Changing CSV schema without locking one canonical contract can break figure generation again.
- Archiving `final_run_scripts/` before the new reporting path works can remove orientation context too soon.
- Over-refactoring into a deeper package layout will burn time without fixing the recruiter-facing problem.
- Treating the archival pruning scripts as supported will weaken credibility because they currently fail plain-Python compilation.

# Execution Order
1. Add root hygiene files:
   - `README.md` scaffold
   - `.gitignore`
   - `LICENSE`
   - `requirements.txt`
   - create target folders

2. Move canonical artifacts first:
   - move or copy `experiment_results_full_runs/canonical_summaries/` to `results/canonical_summaries/`
   - move or copy `figures/` to `assets/figures/`
   - keep originals until validation passes

3. Extract reporting logic into `src/reporting/` and implement `scripts/build_canonical_summary.py`.

4. Lock the canonical CSV contract at `results/experiment_summary.csv` using the report-facing column names.

5. Implement `scripts/make_figures.py` against that CSV contract and regenerate figures into `assets/figures/`.

6. Implement `scripts/smoke_run.py` to validate the supported path in a temporary directory.

7. Add `tests/test_summary_pipeline.py` and make it exercise the same reporting pipeline.

8. Add the lightweight GitHub Action and keep it limited to the supported path.

9. Rewrite the README around the new supported path and key results.

10. Move `final submissions/` to `docs/academic_archive/`.

11. After smoke checks and CI pass:
   - demote `final_run_scripts/` to `docs/academic_archive/original_run_scripts/`
   - remove obsolete `summary_scripts/`

12. Remove tracked `.DS_Store` files and later remove portfolio/meta planning files from the recruiter-facing main surface.

# Definition of Success for Next Stage
The repo is on track after restructuring and reproducibility work if all of the following are true:

- A reviewer can understand the repo in under 60 seconds from the README.
- `requirements.txt` installs a working environment for the supported reporting path.
- The canonical CSV can be regenerated from tracked JSON artifacts with one command.
- The key figures can be regenerated from that CSV with one command.
- One smoke command and one CI workflow validate that path.
- The paper and course-style materials are visibly archival, not the main surface.
- The raw Colab-export pruning scripts are no longer the supported entry path.
- The repo still preserves the original research artifacts and experimental context instead of pretending to be a product system.
