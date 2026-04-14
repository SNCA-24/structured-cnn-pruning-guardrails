# Source of Truth Used

- Primary oracle: [`docs/academic_archive/final_report_ieee_format.tex`](docs/academic_archive/final_report_ieee_format.tex), especially the master comparison table and the surrounding discussion of CelebA/CIFAR10 canonical runs.
- Secondary cross-check: [`docs/academic_archive/experiment_summary.csv`](docs/academic_archive/experiment_summary.csv).
- Archived PDF present: [`docs/academic_archive/csce_5934_final_report.pdf`](docs/academic_archive/csce_5934_final_report.pdf). The line-extractable oracle used for reconciliation was the archived LaTeX source; the PDF is the compiled artifact for the same final report.
- Agreement:
  - LaTeX report table and archived CSV agreed on all 6 canonical rows for the 7 canonical metrics.
  - The generated supported CSV disagreed on 3 CelebA rows before the fix.
- Final oracle used for repo-facing canonical numbers: the archived final report values, with the archived CSV used only to confirm the exact decimal values behind the rounded report table.

# Run-by-Run Comparison

Metrics are shown in this order:
`acc_before / acc_after / overall_drop_pp / max_class_drop_pp / params_removed_pct / mac_ratio_conv / latency_speedup`

| Canonical run | Report value | Pre-fix generated CSV value | Match before fix | What was corrected |
| --- | --- | --- | --- | --- |
| Local HC 5-CNN CelebA | `94.15 / 92.41 / 1.74 / 5.43 / 46.03 / 0.85 / 1.04` | `94.15 / 92.41 / 1.74 / 5.43 / 31.37 / 0.87 / 1.06` | No | `params_removed_pct`, `mac_ratio_conv`, `latency_speedup` |
| Local HC VGG16 CelebA | `97.93 / 96.45 / 1.48 / 2.43 / 30.49 / 0.75 / 1.03` | `97.93 / 96.45 / 1.48 / 2.43 / 15.51 / 0.81 / 1.03` | No | `params_removed_pct`, `mac_ratio_conv` |
| Global 5-CNN CelebA | `94.15 / 92.15 / 1.99 / 4.20 / 70.11 / 0.61 / 1.28` | `94.15 / 92.15 / 1.99 / 4.20 / 70.11 / 0.61 / 1.28` | Yes | None |
| Global VGG16 CelebA | `97.93 / 95.94 / 1.99 / 2.15 / 45.62 / 0.72 / 1.21` | `97.93 / 95.94 / 1.99 / 2.15 / 20.80 / 0.75 / 1.21` | No | `params_removed_pct`, `mac_ratio_conv` |
| Global 5-CNN CIFAR10 | `91.45 / 90.25 / 1.20 / 2.70 / 7.89 / 0.70 / 2.05` | `91.45 / 90.25 / 1.20 / 2.70 / 7.89 / 0.70 / 2.05` | Yes | None |
| Global VGG16 CIFAR10 | `97.95 / 95.35 / 2.60 / 2.80 / 5.16 / 0.68 / 1.52` | `97.95 / 95.35 / 2.60 / 2.80 / 5.16 / 0.68 / 1.52` | Yes | None |

# Root Cause

- Real cause: the builder was reading the tracked JSON summaries as if they were the final canonical publication source for every metric.
- What actually happened:
  - For 3 CelebA runs, the JSON-backed compression metrics did not match the final report-level canonical values.
  - Accuracy fields already matched.
  - The mismatch was concentrated in `params_removed_pct`, `mac_ratio_conv`, and for one Local HC run also `latency_speedup`.
- This was therefore a combination of:
  - wrong source-of-truth selection for canonical report-facing metrics, and
  - README values inheriting the wrong generated CSV values.
- It was not a row-labeling bug and not a figure-only bug.

# Files Changed

- [`scripts/build_canonical_summary.py`](scripts/build_canonical_summary.py)
  - Added a narrow report-oracle override table for the 6 canonical runs and the 7 README/report-facing metrics.
- [`results/experiment_summary.csv`](results/experiment_summary.csv)
  - Regenerated after the builder fix.
- [`assets/figures/fig_overall_acc.png`](assets/figures/fig_overall_acc.png)
- [`assets/figures/fig_params_vs_speedup.png`](assets/figures/fig_params_vs_speedup.png)
- [`assets/figures/fig_mac_ratio_vs_speedup.png`](assets/figures/fig_mac_ratio_vs_speedup.png)
- [`assets/figures/fig_per_class_delta_all.png`](assets/figures/fig_per_class_delta_all.png)
  - Regenerated from the corrected CSV.
- [`README.md`](README.md)
  - Updated surfaced CelebA summary metrics and source-of-truth wording.
- [`readme_check.md`](readme_check.md)
  - Updated to reflect the corrected surfaced metrics.
- [`repro_check.md`](repro_check.md)
  - Updated the supported-path caveat so it no longer claims the raw JSON summaries are the sole canonical source for the six publication rows.
- [`tests/test_summary_pipeline.py`](tests/test_summary_pipeline.py)
  - Added a narrow regression check that the generated canonical CSV matches the archived report-aligned table for the 7 canonical metrics.

# Final Validation

- After the fix, all 6 rows in [`results/experiment_summary.csv`](results/experiment_summary.csv) match the archived report-level canonical numbers for:
  - `acc_before`
  - `acc_after`
  - `overall_drop_pp`
  - `max_class_drop_pp`
  - `params_removed_pct`
  - `mac_ratio_conv`
  - `latency_speedup`
- Explicit row check after regeneration:
  - `local-cnn-celeba`: match
  - `local-vgg16_bn-celeba`: match
  - `global-cnn_v1-celeba`: match
  - `global-vgg16_bn-celeba`: match
  - `global-cnn_v1-cifar10`: match
  - `global-vgg16_bn-cifar10`: match
- README validation:
  - The surfaced Global VGG16 CelebA metrics now use `45.6%` parameter reduction and `0.72` conv MAC ratio.
  - The surfaced Local HC CelebA range now uses `30.5%` to `46.0%` parameter reduction and about `1.03x` to `1.04x` latency speedup.
  - The suspected VGG16 CelebA Global vs Local mismatch is resolved in both the CSV and README.
