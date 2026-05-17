# Structured CNN Pruning Under Guard Rails

A research-grade structured CNN pruning project that compares local hierarchical clustering and global filter scoring under explicit overall and per-class accuracy guard rails, with a supported reporting path for canonical metrics and figures.

## Tech Stack Snapshot

- **ML / Research:** Python, PyTorch, torchvision
- **Reporting / Evaluation:** CSV, JSON, Matplotlib
- **Verification / Engineering:** pytest, GitHub Actions

## Why This Project Exists

Structured pruning is only useful in practice if compression gains do not hide unacceptable accuracy regressions or class-specific failures. This project studies that tradeoff directly: how much structured pruning can be applied to CNN backbones before explicit overall and per-class accuracy budgets are violated.

The project also addresses a second engineering problem that matters in portfolios and real ML workflows: turning a large, experiment-heavy research artifact into a narrower, inspectable, reproducible surface. In this repository, that supported surface is the reporting pipeline that rebuilds canonical summaries and figures from tracked artifacts.

## What This Project Builds

This repository includes:

- archival PyTorch pruning workflows for **Local HC** and **Global scoring** approaches
- canonical experiment artifacts for six publication runs
- a supported reporting pipeline that rebuilds `results/experiment_summary.csv`
- figure generation for public-facing experiment summaries
- smoke tests and pytest coverage for the supported reporting path
- lightweight GitHub Actions CI for the supported path

This repository does **not** currently claim:

- full rerun reproducibility for the original expensive pruning experiments
- a production deployment or hosted service
- a clean supported execution surface for the large Colab-export pruning scripts

## Architecture / Workflow

```mermaid
flowchart LR
    A["Public datasets and trained baselines<br/>CelebA / binary CIFAR10 tasks"] --> B["Archival pruning workflows<br/>Local HC / Global scoring"]
    B --> C["Tracked canonical summaries<br/>results/canonical_summaries/*.json"]
    C --> D["Canonical summary builder<br/>scripts/build_canonical_summary.py"]
    D --> E["results/experiment_summary.csv"]
    E --> F["Figure generator<br/>scripts/make_figures.py"]
    E --> G["Smoke test and pytest checks"]
    F --> H["assets/figures/*.png"]
    E --> I["README surfaced metrics"]
    H --> I
```

## Key Features

- Compares **Local HC** and **Global scoring** pruning under explicit guard rails.
- Tracks **overall accuracy**, **per-class accuracy**, **parameter reduction**, **conv MAC ratio**, **latency speedup**, and **pruning overhead**.
- Preserves six canonical experiment runs in a single consolidated summary table.
- Reconciles README-facing canonical metrics to archived final report values where tracked JSON compression fields differ.
- Generates reusable figure artifacts directly from the canonical CSV.
- Includes smoke validation and CI for the supported reporting workflow.

## Technical Implementation

### Core Components

- [`final_run_scripts/`](final_run_scripts/): archival experiment code for the original pruning workflows
- [`scripts/build_canonical_summary.py`](scripts/build_canonical_summary.py): builds the supported canonical CSV from tracked JSON summaries
- [`scripts/make_figures.py`](scripts/make_figures.py): generates figure PNGs from the canonical CSV
- [`scripts/smoke_run.py`](scripts/smoke_run.py): validates the supported path end to end in a temporary directory
- [`tests/test_summary_pipeline.py`](tests/test_summary_pipeline.py): checks CSV schema, archived-report field agreement, and figure generation
- [`.github/workflows/ci.yml`](.github/workflows/ci.yml): installs supported dependencies and runs smoke plus pytest

### Execution Flow

1. Read tracked summary JSON files from [`results/canonical_summaries/`](results/canonical_summaries/).
2. Infer experiment metadata and extract baseline/final metrics, compression data, and timing fields.
3. Override the seven README-facing canonical metrics with archived report values for the six publication runs where needed.
4. Write the supported master table to [`results/experiment_summary.csv`](results/experiment_summary.csv).
5. Generate the public figures under [`assets/figures/`](assets/figures/).
6. Verify the path with smoke and pytest in CI.

### Outputs / Artifacts

- [`results/experiment_summary.csv`](results/experiment_summary.csv): canonical six-run summary table
- [`assets/figures/fig_overall_acc.png`](assets/figures/fig_overall_acc.png)
- [`assets/figures/fig_params_vs_speedup.png`](assets/figures/fig_params_vs_speedup.png)
- [`assets/figures/fig_mac_ratio_vs_speedup.png`](assets/figures/fig_mac_ratio_vs_speedup.png)
- [`assets/figures/fig_per_class_delta_all.png`](assets/figures/fig_per_class_delta_all.png)

### Verification Hooks

- `python scripts/smoke_run.py`
- `pytest -q tests/test_summary_pipeline.py`
- GitHub Actions job in [`.github/workflows/ci.yml`](.github/workflows/ci.yml)

## Data / Inputs / Assumptions

- The archived research workflow uses **CelebA** and a **binary task derived from CIFAR10**.
- The archived report states:
  - CelebA uses a `10,000` image training split, a `6,000` image prune-reference split, and a `19,867` image evaluation split.
  - CIFAR10 uses comparable train/prune-reference sizes and an evaluation split of about `2,000` images.
- Inputs are image classification tasks resized to `224 x 224` and evaluated on binary labels.
- Raw datasets and trained checkpoints are **not** committed in the supported path.
- Users who rerun archival experiments must obtain CelebA and CIFAR10 from their official sources and comply with the respective dataset terms.
- The supported reporting workflow runs entirely from tracked repository artifacts under [`results/canonical_summaries/`](results/canonical_summaries/); it does not require downloading the original datasets.
- Post-pruning metrics are measured **without fine-tuning after pruning**, per the archived report.

## Methodology / Approach

### Local HC Pruning

- Operates within a layer or block rather than ranking filters globally.
- Uses similarity-driven hierarchical clustering to merge or remove redundant filters.
- Applies accuracy checks after candidate structural changes and rolls back invalid changes.

### Global Scoring Pruning

- Builds a global candidate pool across prunable layers.
- Uses fused filter scores derived from **Taylor saliency**, **HRank-style activations**, and **BN-gamma magnitudes**.
- Applies an economics-aware benefit stage so pruning decisions reflect expected MAC and parameter savings.
- Uses hard channel floors, per-step and cumulative guard checks, and rollback/soft-lock behavior to avoid collapse.

### Guard Rails and Metrics

- **CelebA guard rails:** `2 pp` overall accuracy drop, `6 pp` per-class drop
- **CIFAR10 guard rails:** `3 pp` overall accuracy drop, `9 pp` per-class drop
- Canonical metrics include:
  - overall accuracy before/after
  - worst per-class drop
  - parameter reduction
  - conv MAC ratio
  - latency speedup
  - pruning overhead / evaluation timing

## Evaluation / Results

The supported summary table in [`results/experiment_summary.csv`](results/experiment_summary.csv) contains six canonical runs.

| Approach | Backbone | Dataset | Overall Drop | Max Class Drop | Params Pruned | Conv MAC Ratio | Latency Speedup |
|---|---|---:|---:|---:|---:|---:|---:|
| Local HC | 5-CNN | CelebA | 1.74 pp | 5.43 pp | 46.03% | 0.85 | 1.04x |
| Local HC | VGG16-BN | CelebA | 1.48 pp | 2.43 pp | 30.49% | 0.75 | 1.03x |
| Global | 5-CNN | CelebA | 1.99 pp | 4.20 pp | 70.11% | 0.61 | 1.28x |
| Global | VGG16-BN | CelebA | 1.99 pp | 2.15 pp | 45.62% | 0.72 | 1.21x |
| Global | 5-CNN | CIFAR10 | 1.20 pp | 2.70 pp | 7.89% | 0.70 | 2.05x |
| Global | VGG16-BN | CIFAR10 | 2.60 pp | 2.80 pp | 5.16% | 0.68 | 1.52x |

What these results show:

- **Global pruning** is consistently more aggressive than Local HC under the same guard rails.
- On **CelebA 5-CNN**, Global pruning gets the strongest compression result: `70.11%` parameters pruned with `1.28x` latency speedup.
- On **CIFAR10 5-CNN**, the best speedup is `2.05x`, even though total parameter reduction is modest, which shows the value of targeting high-MAC layers.
- **Local HC** is more conservative and simpler, but it leaves more redundancy in the model.

## Demo / Screenshots / Example Outputs

The repository includes generated figure artifacts for the supported path.

| Output | Preview |
|---|---|
| Overall accuracy before vs after pruning | ![Overall accuracy](assets/figures/fig_overall_acc.png) |
| Params pruned vs latency speedup | ![Params vs speedup](assets/figures/fig_params_vs_speedup.png) |
| Conv MAC ratio vs latency speedup | ![MAC ratio vs speedup](assets/figures/fig_mac_ratio_vs_speedup.png) |
| Per-class accuracy change | ![Per-class delta](assets/figures/fig_per_class_delta_all.png) |

## Reproducibility / Quickstart

### Supported Path

This is the supported path for the repository in its current state. It rebuilds the canonical CSV and figures from tracked summaries; it does **not** rerun the original pruning experiments from scratch.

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

Run the smoke validation:

```bash
python scripts/smoke_run.py
```

Run the tests:

```bash
pytest -q tests/test_summary_pipeline.py
```

Expected supported-path outputs:

- a six-row [`results/experiment_summary.csv`](results/experiment_summary.csv)
- four PNG figures under [`assets/figures/`](assets/figures/)
- smoke output ending with `Supported reporting path smoke check passed.`

### Environment Notes

- No `.env` file is required for the supported reporting path.
- The original pruning workflows in [`final_run_scripts/`](final_run_scripts/) are archival and should not be treated as the supported reproducibility surface.

## Repository Structure

```text
structured-cnn-pruning-guardrails/
├── assets/
│   └── figures/
├── docs/
│   ├── academic_archive/
│   └── internal_review/
├── final_run_scripts/
├── results/
│   ├── canonical_summaries/
│   └── experiment_summary.csv
├── scripts/
├── src/
│   └── reporting/
├── tests/
├── hard_floor_settings.csv
├── requirements.txt
└── README.md
```

## What I Personally Built / Ownership

This repository is based on an academic directed-study research project. The public repo is intentionally framed around the current supported artifact and the visible repository contents rather than unsupported claims about the exact collaboration split behind every historical file.

The repository visibly demonstrates work on:

- the pruning workflows and experiment artifacts included under [`final_run_scripts/`](final_run_scripts/) and [`results/`](results/)
- the supported reporting path in [`scripts/`](scripts/)
- the validation checks in [`tests/`](tests/) and [`.github/workflows/ci.yml`](.github/workflows/ci.yml)
- the figure generation and recruiter-facing result surfacing in [`assets/figures/`](assets/figures/) and this README

It includes:

- preserving and organizing the structured-pruning experiment artifacts and final report materials
- creating a supported reporting path that rebuilds the canonical summary CSV and figures from tracked artifacts
- reconciling public README-facing metrics to the final archived report values
- adding smoke validation, pytest coverage, and GitHub Actions CI for the supported path
- restructuring the repository so supported, archival, and internal-review materials are clearly separated
- documenting the methodology, results, tradeoffs, and limitations in a recruiter-readable README


Scope boundaries:

- CelebA and CIFAR10 are public datasets and are not redistributed in this repository.
- The archived pruning scripts and academic report materials are preserved as research history, not presented as a production deployment.
- The supported execution surface is the reporting and validation workflow, not a full rerun of all original pruning experiments.

## Design Decisions and Tradeoffs

| Decision | Why | Tradeoff / Alternative |
|---|---|---|
| Keep a narrow supported path around reporting artifacts | Makes the repo runnable and inspectable without promising full experiment reruns | Does not expose end-to-end pruning reruns as the public execution surface |
| Reconcile canonical CSV metrics to archived report values | Keeps recruiter-facing metrics aligned with the final report table | Adds explicit override logic because some tracked JSON compression fields differ |
| Preserve `final_run_scripts/` as archival code | Keeps the strongest research/engineering substance visible | The public repo still contains large monolithic Colab-export scripts |
| Evaluate with overall and per-class guard rails | Better reflects real deployment risk than top-line accuracy alone | Adds more complexity to pruning logic and result interpretation |
| Track params, MACs, latency, and overhead together | Connects model compression to practical deployment tradeoffs | Requires a broader evaluation surface than accuracy-only reporting |

## Limitations / Honest Scope

- This repository does **not** verify a production deployment, hosted API, or real-user adoption.
- The supported path is **reporting-first**. It regenerates canonical summaries and figures from tracked artifacts rather than rerunning expensive pruning jobs.
- The original pruning code is still monolithic and Colab-export-heavy.
- The repository does not currently ship Docker packaging, a model-serving layer, or a cleaned modular pruning framework.
- Some tracked JSON-local compression metrics differ from the archived final report for three CelebA runs, so the supported CSV deliberately reconciles the final public numbers.

This project demonstrates structured pruning research, evaluation rigor, and artifact-to-report reproducibility work. It does **not** claim full production MLOps coverage.

## Future Improvements

- Extract smaller reusable modules from the archival pruning scripts.
- Add a compact architecture or pruning-control-flow diagram for the archival execution path.
- Add one lightweight reproducible mini-run or synthetic smoke configuration for the pruning code itself.
- Move research configuration artifacts into a clearer config/module layout.
- Expand validation around row ordering, artifact integrity, and figure-content checks.

## Skills Demonstrated

### AI / ML

- structured pruning
- CNN / VGG model optimization
- guard-rail-aware evaluation
- latency / MAC / parameter tradeoff analysis
- class-aware accuracy analysis

### Research / Evaluation

- controlled canonical experiment comparison
- metric reconciliation and result surfacing
- offline evaluation design
- report-to-artifact consistency checks

### Engineering / Systems

- Python scripting for artifact pipelines
- reproducible reporting workflows
- smoke testing and pytest coverage
- GitHub Actions CI
- repository curation and supported-vs-archival boundary design

### Product / Communication

- public-facing technical documentation
- honest scope definition
- recruiter-friendly result summarization
- interview-ready articulation of tradeoffs and limitations
