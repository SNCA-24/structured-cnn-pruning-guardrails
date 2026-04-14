#!/usr/bin/env python3
"""End-to-end smoke check for the supported reporting path."""

from __future__ import annotations

import csv
import subprocess
import sys
import tempfile
from pathlib import Path


EXPECTED_FIGURES = {
    "fig_overall_acc.png",
    "fig_params_vs_speedup.png",
    "fig_mac_ratio_vs_speedup.png",
    "fig_per_class_delta_all.png",
}

REQUIRED_COLUMNS = {
    "exp_id",
    "approach",
    "backbone",
    "dataset",
    "acc_before",
    "acc_after",
    "overall_drop_pp",
    "max_class_drop_pp",
    "params_removed_pct",
    "mac_ratio_conv",
    "latency_speedup",
    "d0_pp",
    "d1_pp",
}


def main() -> int:
    repo_root = Path(__file__).resolve().parents[1]
    canonical_dir = repo_root / "results" / "canonical_summaries"
    if not canonical_dir.is_dir():
        raise SystemExit(f"Missing canonical summaries at {canonical_dir}")

    with tempfile.TemporaryDirectory() as tmpdir:
        tmpdir_path = Path(tmpdir)
        output_csv = tmpdir_path / "experiment_summary.csv"
        output_figures = tmpdir_path / "figures"

        build_cmd = [
            sys.executable,
            str(repo_root / "scripts" / "build_canonical_summary.py"),
            "--input-dir",
            str(canonical_dir),
            "--output-csv",
            str(output_csv),
        ]
        build = subprocess.run(build_cmd, check=False)
        if build.returncode != 0:
            return int(build.returncode)
        if not output_csv.exists():
            raise SystemExit("Summary builder did not create the expected CSV output.")

        with output_csv.open(newline="") as handle:
            rows = list(csv.DictReader(handle))
        if len(rows) != 6:
            raise SystemExit(f"Expected 6 canonical rows, found {len(rows)}.")
        missing_columns = REQUIRED_COLUMNS.difference(rows[0].keys())
        if missing_columns:
            raise SystemExit(f"Missing required columns in supported CSV: {sorted(missing_columns)}")

        figure_cmd = [
            sys.executable,
            str(repo_root / "scripts" / "make_figures.py"),
            "--input-csv",
            str(output_csv),
            "--output-dir",
            str(output_figures),
        ]
        figure = subprocess.run(figure_cmd, check=False)
        if figure.returncode != 0:
            return int(figure.returncode)

        found = {path.name for path in output_figures.glob("*.png")}
        missing_figures = EXPECTED_FIGURES.difference(found)
        if missing_figures:
            raise SystemExit(f"Missing expected figures: {sorted(missing_figures)}")

    print("Supported reporting path smoke check passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
