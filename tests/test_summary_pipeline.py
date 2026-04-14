import csv
import subprocess
import sys
from pathlib import Path


EXPECTED_FIGURES = {
    "fig_overall_acc.png",
    "fig_params_vs_speedup.png",
    "fig_mac_ratio_vs_speedup.png",
    "fig_per_class_delta_all.png",
}

REPORT_FIELDS = [
    "acc_before",
    "acc_after",
    "overall_drop_pp",
    "max_class_drop_pp",
    "params_removed_pct",
    "mac_ratio_conv",
    "latency_speedup",
]


def test_summary_builder_outputs_supported_schema(tmp_path):
    repo_root = Path(__file__).resolve().parents[1]
    out_csv = tmp_path / "experiment_summary.csv"

    completed = subprocess.run(
        [
            sys.executable,
            str(repo_root / "scripts" / "build_canonical_summary.py"),
            "--input-dir",
            str(repo_root / "results" / "canonical_summaries"),
            "--output-csv",
            str(out_csv),
        ],
        check=False,
    )

    assert completed.returncode == 0
    assert out_csv.exists()

    with out_csv.open(newline="") as handle:
        rows = list(csv.DictReader(handle))

    assert len(rows) == 6
    assert {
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
    }.issubset(rows[0].keys())

    report_csv = repo_root / "docs" / "academic_archive" / "experiment_summary.csv"
    with report_csv.open(newline="") as handle:
        report_rows = {row["exp_id"]: row for row in csv.DictReader(handle)}

    generated_rows = {row["exp_id"]: row for row in rows}
    assert generated_rows.keys() == report_rows.keys()

    for exp_id, report_row in report_rows.items():
        for field in REPORT_FIELDS:
            assert float(generated_rows[exp_id][field]) == float(report_row[field])


def test_make_figures_generates_expected_outputs(tmp_path):
    repo_root = Path(__file__).resolve().parents[1]
    out_csv = tmp_path / "experiment_summary.csv"
    figures_dir = tmp_path / "figures"

    build = subprocess.run(
        [
            sys.executable,
            str(repo_root / "scripts" / "build_canonical_summary.py"),
            "--input-dir",
            str(repo_root / "results" / "canonical_summaries"),
            "--output-csv",
            str(out_csv),
        ],
        check=False,
    )
    assert build.returncode == 0

    figures = subprocess.run(
        [
            sys.executable,
            str(repo_root / "scripts" / "make_figures.py"),
            "--input-csv",
            str(out_csv),
            "--output-dir",
            str(figures_dir),
        ],
        check=False,
    )
    assert figures.returncode == 0

    found = {path.name for path in figures_dir.glob("*.png")}
    assert EXPECTED_FIGURES.issubset(found)
