#!/usr/bin/env python3
"""Generate supported figures from the canonical summary CSV."""

from __future__ import annotations

import argparse
import csv
import os
import tempfile
from pathlib import Path
from typing import Any


CANONICAL_ORDER = [
    ("local", "cnn", "celeba"),
    ("local", "vgg16_bn", "celeba"),
    ("global", "cnn_v1", "celeba"),
    ("global", "vgg16_bn", "celeba"),
    ("global", "cnn_v1", "cifar10"),
    ("global", "vgg16_bn", "cifar10"),
]

EXPECTED_FIGURES = [
    "fig_overall_acc.png",
    "fig_params_vs_speedup.png",
    "fig_mac_ratio_vs_speedup.png",
    "fig_per_class_delta_all.png",
]


def _load_rows(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with path.open(newline="") as handle:
        reader = csv.DictReader(handle)
        for raw in reader:
            clean: dict[str, Any] = {}
            for key, value in raw.items():
                if value in (None, ""):
                    clean[key] = None
                    continue
                try:
                    clean[key] = float(value)
                except ValueError:
                    clean[key] = value
            rows.append(clean)
    return rows


def _sort_key(row: dict[str, Any]) -> tuple[int, str]:
    key = (str(row["approach"]), str(row["backbone"]), str(row["dataset"]))
    try:
        return (CANONICAL_ORDER.index(key), str(row["exp_id"]))
    except ValueError:
        return (len(CANONICAL_ORDER), str(row["exp_id"]))


def _pretty_labels(row: dict[str, Any]) -> dict[str, str]:
    approach_label = "Local HC" if row["approach"] == "local" else "Global"
    backbone_label = "5-CNN" if "cnn" in str(row["backbone"]) else "VGG16"
    dataset_label = "CelebA" if row["dataset"] == "celeba" else "CIFAR10"
    return {
        "approach": approach_label,
        "backbone": backbone_label,
        "dataset": dataset_label,
    }


def _require_columns(rows: list[dict[str, Any]], columns: set[str]) -> None:
    if not rows:
        raise SystemExit("Input CSV is empty.")
    missing = columns.difference(rows[0].keys())
    if missing:
        raise SystemExit(f"Input CSV is missing required columns: {sorted(missing)}")


def make_figures(rows: list[dict[str, Any]], output_dir: Path) -> list[Path]:
    cache_root = Path(tempfile.gettempdir()) / "featuremap_pruning_mpl_cache"
    cache_root.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("MPLCONFIGDIR", str(cache_root))
    os.environ.setdefault("XDG_CACHE_HOME", str(cache_root))

    try:
        import matplotlib.pyplot as plt  # type: ignore
    except Exception as exc:  # pragma: no cover
        raise SystemExit(f"matplotlib is required for figure generation: {exc}") from exc

    _require_columns(
        rows,
        {
            "approach",
            "backbone",
            "dataset",
            "acc_before",
            "acc_after",
            "params_removed_pct",
            "mac_ratio_conv",
            "latency_speedup",
            "d0_pp",
            "d1_pp",
        },
    )

    output_dir.mkdir(parents=True, exist_ok=True)
    rows_sorted = sorted(rows, key=_sort_key)

    labels = []
    for row in rows_sorted:
        label = _pretty_labels(row)
        labels.append(f"{label['approach']}\n{label['backbone']}\n{label['dataset']}")

    x = range(len(rows_sorted))
    width = 0.35
    written: list[Path] = []

    acc_before = [100.0 * float(row["acc_before"]) for row in rows_sorted]
    acc_after = [100.0 * float(row["acc_after"]) for row in rows_sorted]
    plt.figure(figsize=(8, 4))
    plt.bar([i - width / 2 for i in x], acc_before, width, label="Baseline")
    plt.bar([i + width / 2 for i in x], acc_after, width, label="Pruned")
    plt.xticks(list(x), labels, rotation=0, ha="center")
    plt.ylabel("Accuracy (%)")
    plt.title("Overall Accuracy Before vs After Pruning")
    plt.legend()
    plt.tight_layout()
    plt.subplots_adjust(bottom=0.25)
    out = output_dir / "fig_overall_acc.png"
    plt.savefig(out, dpi=200)
    plt.close()
    written.append(out)

    params_pruned = [float(row["params_removed_pct"]) for row in rows_sorted]
    speedup = [float(row["latency_speedup"]) for row in rows_sorted]
    plt.figure(figsize=(6, 4))
    plt.scatter(params_pruned, speedup)
    for pp, sp, label in zip(params_pruned, speedup, labels):
        plt.annotate(label, (pp, sp), fontsize=8, xytext=(3, 3), textcoords="offset points")
    plt.xlabel("Params Pruned (%)")
    plt.ylabel("Latency Speedup (x)")
    plt.title("Params Pruned vs Latency Speedup")
    plt.tight_layout()
    out = output_dir / "fig_params_vs_speedup.png"
    plt.savefig(out, dpi=200)
    plt.close()
    written.append(out)

    mac_ratio = [float(row["mac_ratio_conv"]) for row in rows_sorted]
    plt.figure(figsize=(6, 4))
    plt.scatter(mac_ratio, speedup)
    for mr, sp, label in zip(mac_ratio, speedup, labels):
        plt.annotate(label, (mr, sp), fontsize=8, xytext=(3, 3), textcoords="offset points")
    plt.xlabel("Conv MAC Ratio (After / Before)")
    plt.ylabel("Latency Speedup (x)")
    plt.title("Conv MAC Ratio vs Latency Speedup")
    plt.tight_layout()
    out = output_dir / "fig_mac_ratio_vs_speedup.png"
    plt.savefig(out, dpi=200)
    plt.close()
    written.append(out)

    d0 = [float(row["d0_pp"]) for row in rows_sorted]
    d1 = [float(row["d1_pp"]) for row in rows_sorted]
    plt.figure(figsize=(10, 4))
    plt.bar([i - width / 2 for i in x], d0, width, label="Class 0")
    plt.bar([i + width / 2 for i in x], d1, width, label="Class 1")
    plt.axhline(0.0, color="black", linewidth=0.8)
    plt.xticks(list(x), labels, rotation=0, ha="center")
    plt.ylabel("Accuracy Change (pp)")
    plt.title("Per-Class Accuracy Change")
    plt.legend()
    plt.tight_layout()
    out = output_dir / "fig_per_class_delta_all.png"
    plt.savefig(out, dpi=200)
    plt.close()
    written.append(out)

    return written


def main() -> int:
    repo_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(
        description="Generate the supported figures from the canonical summary CSV."
    )
    parser.add_argument(
        "--input-csv",
        default=str(repo_root / "results" / "experiment_summary.csv"),
        help="Canonical summary CSV path.",
    )
    parser.add_argument(
        "--output-dir",
        default=str(repo_root / "assets" / "figures"),
        help="Directory to write figure PNGs into.",
    )
    args = parser.parse_args()

    input_csv = Path(args.input_csv).resolve()
    if not input_csv.exists():
        raise SystemExit(f"Input CSV does not exist: {input_csv}")

    rows = _load_rows(input_csv)
    written = make_figures(rows, Path(args.output_dir).resolve())
    for path in written:
        print(f"Wrote {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
