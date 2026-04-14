**Repo Scorecard**

**Repo**  
`featuremap_pruning` (`5934 Directed Study - Final Submission`)

**Summary**  
- Problem solved: Structured CNN pruning under explicit overall/per-class accuracy guard rails, with latency/compression tradeoff analysis.
- What is built: Three large pruning run scripts, two summary/figure generation scripts, canonical JSON/Markdown experiment outputs, generated figures, and a final report PDF/LaTeX source.
- Current state: Strong research artifact, weak GitHub artifact. Results exist, but the repository is not packaged or documented like a recruiter-facing MLE repo.

**Scoring**  
- Role relevance (25): `4/5 -> 20/25`  
  Evidence: Highly relevant to MLE because it shows model compression, PyTorch implementation, latency measurement, and tradeoff analysis (`final_run_scripts/`, `experiment_results_full_runs/canonical_summaries/`, `final submissions/experiment_summary.csv`). Weak relevance to DE, moderate to DS.
- Engineering signal (20): `2/5 -> 8/20`  
  Evidence: Some real engineering is visible in the summary pipeline and metrics extraction (`summary_scripts/aggregate_summaries.py`), but the main execution surface is three monolithic Colab exports (`final_run_scripts/global_celeba_s2.py`, `final_run_scripts/global_cifar10_s2.py`, `final_run_scripts/local_celeba_s2.py`). No `README`, no environment file, no packaging, no tests, no CI, no Docker, no Makefile, no `.github`, no notebooks. `summary_scripts/make_tables_and_figures.py` depends on a missing tracked file `experiment_results_full_runs/experiment_summary_v2.csv`, so a top-level reproducibility path is broken.
- ML depth (15): `4/5 -> 12/15`  
  Evidence: This is the strongest part of the repo. There are multiple backbones/datasets, per-class metrics, guard-rail thresholds, timing breakdowns, MAC/parameter analysis, and ROI calculations visible in canonical summaries (`experiment_results_full_runs/canonical_summaries/phase4_summary_global_cnn_cifar10_s2.json`) and consolidated results (`final submissions/experiment_summary.csv`).
- Differentiation (15): `3/5 -> 9/15`  
  Evidence: The topic is more distinctive than a standard student classifier repo because it focuses on constrained pruning with latency/ROI analysis. However, the repo presentation does not surface that clearly; without opening the report and summaries, it mostly looks like a submission dump.
- Resume/story value (15): `3/5 -> 9/15`  
  Evidence: The underlying story is good for MLE positioning: deployment-aware pruning, evaluation rigor, and tradeoff thinking. In current form, the repo undersells that story because there is no recruiter-friendly entrypoint, no quickstart, and no architecture/pipeline explanation.
- Polish effort (10): `3/5 -> 6/10`  
  Evidence: Medium effort. The hard part already exists: experiments, report, figures, and outputs. But converting this into a strong portfolio repo still requires non-trivial refactoring because the main code is notebook-export Python and the execution pipeline is not cleanly reproducible.

**Weighted total**  
- Total: `64/100`

**Evidence**  
- Key strengths:  
  Real evaluation rigor is visible in-repo, not just claimed in prose: canonical summaries record baseline/final accuracy, per-class drops, parameter/MAC changes, latency, and pruning overhead (`experiment_results_full_runs/canonical_summaries/`). The repo also includes a report with tradeoff discussion and generated figures/tables (`final submissions/final_report_ieee_format.tex`, `figures/`).
- Key weaknesses:  
  The repository has no `README` or setup/install instructions. The main code is not organized as a reusable codebase; it is stored as very large exported Colab scripts with Colab-specific imports and notebook shell commands (`google.colab`, `files.upload()`, `drive.mount()`, `!kaggle ...`) in `final_run_scripts/`. There is no obvious single supported entrypoint for rerunning training/pruning from a clean machine.
- Missing signals:  
  No tests, no CI/CD, no dependency lockfile, no container/dev environment, no config system, no clean CLI for the main pruning runs, no artifact/versioning story, no sample command sequence in the repo root, and no validation that the full figure-generation path works from tracked files only.
- Strongest hiring signal:  
  Deployment-minded ML evaluation. The repo shows attention to accuracy constraints, per-class failure modes, latency, MACs, and ROI instead of stopping at "model trained, accuracy achieved."
- Biggest reason it underperforms as a portfolio asset:  
  The repository shape does not match the sophistication of the work. A recruiter sees an undocumented academic submission with giant Colab exports before they see the engineering and evaluation depth.

**Recommendation**  
- Priority: `High priority to polish`
- Pin candidate: `Later`
- Portfolio decision: `polished first, then pinned`
- Next 3 fixes:  
  1. Add a recruiter-grade `README` with problem statement, architecture/pipeline diagram, exact setup commands, exact reproduce commands, key metrics table, and a short "why this matters for deployment" section.  
  2. Refactor the Colab-export scripts into a small `src/` package with config-driven CLI entrypoints for baseline training, pruning, and summary generation; remove notebook-only constructs from the supported path.  
  3. Make reproducibility credible: add `requirements.txt` or `pyproject.toml`, fix the missing `experiment_summary_v2.csv` dependency in `summary_scripts/make_tables_and_figures.py`, add one smoke test or GitHub Action that regenerates summaries/figures from tracked canonical outputs.
