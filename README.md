# Feature Map Pruning
Structured CNN pruning under explicit overall and per-class accuracy guard rails, with deployment-aware evaluation across parameter reduction, convolutional MACs, latency, and pruning overhead.

## Why This Project Matters
This repo is research-grade MLE work focused on a practical model optimization question: how much structured pruning can you extract from CNNs before you violate explicit accuracy budgets. The value is not just pruning itself, but the evaluation discipline around it: overall and per-class guard rails, parameter/MAC/latency tradeoffs, and an explicit deployment-aware view of whether pruning complexity is justified.

## Key Results
The supported results below are generated through the reporting path in this repo and reconciled to the final report-level canonical values for the six publication runs. The surfaced table is [`results/experiment_summary.csv`](results/experiment_summary.csv).

| Canonical run | Main outcome |
| --- | --- |
| Global 5-CNN on CelebA | `70.1%` total parameter reduction with `1.28x` latency speedup, while staying within the CelebA guard rails (`1.99 pp` overall drop, `4.20 pp` max per-class drop). |
| Global 5-CNN on CIFAR10 | Best latency result in the tracked runs: `2.05x` speedup with `1.20 pp` overall drop and `2.70 pp` max per-class drop. |
| Global VGG16-BN on CelebA | `1.21x` latency speedup with `45.6%` parameter reduction and `0.72` conv MAC ratio, still within the CelebA guard rails. |
| Local HC on CelebA | More conservative than Global: `30.5%` to `46.0%` parameter reduction and about `1.03x` to `1.04x` latency speedup across the two CelebA runs. |
| Overall pattern | In the tracked canonical outputs, Global pruning uses more of the available accuracy budget and delivers larger compression/speed gains; Local HC is simpler and safer but leaves more redundancy in the model. |

## What Is In This Repo
- [`scripts/`](scripts/): supported reporting-path entrypoints for rebuilding the canonical CSV, regenerating figures, and running a smoke check.
- [`src/reporting/`](src/reporting/): reporting-path package location; intentionally minimal in this stage.
- [`results/`](results/): tracked canonical JSON summaries plus the supported generated summary CSV.
- [`assets/figures/`](assets/figures/): supported figure outputs regenerated from the CSV.
- [`docs/academic_archive/`](docs/academic_archive/): archived report, LaTeX source, and historical submission-era materials.
- [`final_run_scripts/`](final_run_scripts/): original large pruning scripts kept for orientation and research traceability; not the supported execution surface.
- [`.github/workflows/ci.yml`](.github/workflows/ci.yml): lightweight CI that exercises the supported reporting path.

## Supported Path
This is the supported reproducibility path for the repo in its current state.
The same path is exercised in [`.github/workflows/ci.yml`](.github/workflows/ci.yml).

Install:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Generate the canonical summary CSV:

```bash
python scripts/build_canonical_summary.py --input-dir results/canonical_summaries --output-csv results/experiment_summary.csv
```

Generate the figures:

```bash
python scripts/make_figures.py --input-csv results/experiment_summary.csv --output-dir assets/figures
```

Run the smoke validation path:

```bash
python scripts/smoke_run.py
```

Run the reporting-path tests:

```bash
pytest -q tests/test_summary_pipeline.py
```

Artifact flow:

```mermaid
flowchart LR
    A["results/canonical_summaries/*.json"] --> B["results/experiment_summary.csv"]
    B --> C["assets/figures/*.png"]
    B --> D["README surfaced metrics"]
    C --> D
```

## Method Overview
- **Local HC pruning**: a layer-local hierarchical clustering approach that merges or removes redundant filters within a block, with pruning decisions gated by accuracy checks.
- **Global scoring pruning**: a global filter-ranking approach that compares candidates across the network and pushes harder on compression while using floors and rollback logic to avoid collapse.
- **Accuracy guard rails**: pruning is evaluated against explicit overall and per-class accuracy budgets rather than accuracy alone.
- **Evaluation metrics**: the tracked artifacts include overall accuracy, per-class accuracy deltas, parameter reduction, conv MAC ratio, latency speedup, and pruning-overhead fields that support ROI-style analysis.

For the canonical runs reflected here, the archived report context uses stricter guard rails on CelebA (`2 pp` overall, `6 pp` per class) and relaxed guard rails on CIFAR10 (`3 pp` overall, `9 pp` per class).

## Results And Figures
The supported figures below are generated from [`results/experiment_summary.csv`](results/experiment_summary.csv).

![Overall accuracy before vs after pruning](assets/figures/fig_overall_acc.png)
Overall accuracy is preserved tightly across the six canonical runs; the main differences show up in how much of the guard-rail budget each method spends.

![Params pruned vs latency speedup](assets/figures/fig_params_vs_speedup.png)
Global runs push farther on the compression/speed frontier, especially on the 5-CNN backbone.

![Conv MAC ratio vs latency speedup](assets/figures/fig_mac_ratio_vs_speedup.png)
Lower conv MAC ratio generally tracks better latency speedup, but not perfectly; this is why the repo keeps both compute and measured latency metrics.

![Per-class accuracy change](assets/figures/fig_per_class_delta_all.png)
Per-class deltas make the guard-rail story visible: preserving aggregate accuracy is not enough if one class degrades disproportionately.

## Repo Structure
```text
featuremap_pruning/
├── scripts/
├── src/reporting/
├── tests/
├── results/
├── assets/figures/
├── docs/academic_archive/
├── docs/internal_review/
└── final_run_scripts/
```

Important files:
- [`results/experiment_summary.csv`](results/experiment_summary.csv): supported summary table for the canonical runs.
- [`scripts/build_canonical_summary.py`](scripts/build_canonical_summary.py): canonical summary builder for the supported reporting path.
- [`scripts/make_figures.py`](scripts/make_figures.py): figure generator for the supported reporting path.
- [`.github/workflows/ci.yml`](.github/workflows/ci.yml): lightweight CI for the supported path.

## Supported Vs Archival
**Supported**
- Installing the reporting-path dependencies.
- Rebuilding [`results/experiment_summary.csv`](results/experiment_summary.csv) from tracked JSON summaries with report-level canonical metric reconciliation for the six publication runs.
- Regenerating the figures in [`assets/figures/`](assets/figures/).
- Validating that path with [`scripts/smoke_run.py`](scripts/smoke_run.py) and [`tests/test_summary_pipeline.py`](tests/test_summary_pipeline.py).

**Archival only**
- [`final_run_scripts/`](final_run_scripts/) and the original monolithic pruning code.
- [`docs/academic_archive/`](docs/academic_archive/) materials.
- Archived legacy summary-generation scripts in [`docs/academic_archive/legacy_summary_scripts/`](docs/academic_archive/legacy_summary_scripts/) that are preserved for traceability but are no longer the supported path.

**Internal review**
- Portfolio-process notes, validation notes, and polish-stage reviews now live under [`docs/internal_review/`](docs/internal_review/). They are kept for curation traceability but are not part of the recruiter-facing repo surface.

**Intentionally not promised**
- Full rerun of the expensive pruning experiments from scratch.
- A clean supported path through the large Colab-export pruning scripts.
- Full modularization of the pruning framework at this stage.

## Limitations
- The raw pruning scripts are still monolithic and Colab-export-heavy; they are preserved for research traceability, not as the supported interface.
- The supported path focuses on reporting/results regeneration, not on rerunning all original training and pruning jobs.
- The tracked JSON summaries do not fully match the final publication-level compression metrics for all six canonical runs. The supported CSV therefore reconciles those README-facing canonical metrics to the archived final report / LaTeX table rather than exposing mixed values.

## Why This Is Relevant For MLE Roles
This repo shows more than “trained a model.” It shows model optimization under explicit constraints, evaluation rigor beyond top-line accuracy, deployment-aware tradeoff analysis, and the engineering step of turning a research artifact into a supported, inspectable workflow. That maps directly to MLE work where model quality, latency, and operational credibility all matter at once.

## Academic Archive
Archived background materials remain available in [`docs/academic_archive/`](docs/academic_archive/), including:
- [`docs/academic_archive/csce_5934_final_report.pdf`](docs/academic_archive/csce_5934_final_report.pdf)
- [`docs/academic_archive/final_report_ieee_format.tex`](docs/academic_archive/final_report_ieee_format.tex)

They provide useful research context, but they are not the main entry path for this repo.
