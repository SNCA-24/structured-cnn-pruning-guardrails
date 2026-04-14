import argparse
import csv
import json
import os
from typing import Any, Dict, List


PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _safe_get(d: Dict[str, Any], *keys: str, default=None):
    for k in keys:
        if k in d and d[k] is not None:
            return d[k]
    return default


def _to_per_class(src: Dict[str, Any]) -> Dict[str, float]:
    pc = (
        src.get("per_class_acc")
        or src.get("per_class")
        or src.get("per")
        or {}
    )
    out: Dict[str, float] = {}
    for k, v in pc.items():
        out[str(k)] = float(v)
    return out


def _infer_meta_from_path(path: str, blob: Dict[str, Any]) -> Dict[str, Any]:
    """
    Build a small meta dict (run_id, approach, backbone, dataset, floors)
    using JSON 'meta' when present and falling back to filename tokens.
    """
    name = os.path.splitext(os.path.basename(path))[0]
    tokens = name.split("_")

    meta_json = blob.get("meta", {})
    approach = meta_json.get("approach")
    backbone = meta_json.get("backbone")
    dataset = meta_json.get("dataset")

    if approach is None:
        if "local" in tokens:
            approach = "local"
        elif "global" in tokens:
            approach = "global"

    if backbone is None:
        if "cnn" in tokens:
            backbone = "cnn"
        elif "vgg16_bn" in tokens:
            backbone = "vgg16_bn"
        elif "vgg" in tokens:
            backbone = "vgg"

    if dataset is None:
        if "celeba" in tokens:
            dataset = "celeba"
        elif "cifar10" in tokens:
            dataset = "cifar10"

    # Infer floors from tokens like "s2", "s5"
    floors = None
    floor_candidates = [
        t for t in tokens if t.lower().startswith("s") and any(ch.isdigit() for ch in t)
    ]
    if floor_candidates:
        floors = floor_candidates[-1].upper()

    return {
        "run_id": name,
        "approach": approach or "unknown",
        "backbone": backbone or "unknown",
        "dataset": dataset or "unknown",
        "floors": floors or "NA",
    }


def _extract_row(meta: Dict[str, Any], blob: Dict[str, Any]) -> Dict[str, Any]:
    """
    Extract canonical metrics for a single experiment summary.

    Works for both local (phase3) and global (phase4) schemas by preferring
    'experiment_summary' when present and falling back to top-level keys.
    """
    exp = blob.get("experiment_summary") or {}
    if exp:
        baseline = exp.get("baseline", {})
        final = exp.get("final", {})
        compression = exp.get("compression", {})
        ratios = exp.get("ratios", {})
        guards = exp.get("guards", {})
        timing = exp.get("timing", blob.get("timing", {}))
    else:
        baseline = blob.get("baseline", {})
        final = blob.get("final", {})
        compression = blob.get("compression", {})
        ratios = blob.get("ratios", {})
        guards = blob.get("guards", {})
        timing = blob.get("timing", {})

    # Overall accuracy
    acc_base = _safe_get(baseline, "acc_top1", "acc", "overall_acc")
    acc_final = _safe_get(final, "acc_top1", "acc", "overall_acc")

    # Per-class accuracies
    b_pc = _to_per_class(baseline)
    f_pc = _to_per_class(final)

    acc0_base = b_pc.get("0")
    acc0_final = f_pc.get("0")
    acc1_base = b_pc.get("1")
    acc1_final = f_pc.get("1")

    d_overall = (
        float(acc_base) - float(acc_final)
        if acc_base is not None and acc_final is not None
        else None
    )
    d0 = (
        float(acc0_base) - float(acc0_final)
        if acc0_base is not None and acc0_final is not None
        else None
    )
    d1 = (
        float(acc1_base) - float(acc1_final)
        if acc1_base is not None and acc1_final is not None
        else None
    )

    # Params and MACs
    params_before = baseline.get("params_total")
    params_after = final.get("params_total")
    params_pruned_pct = compression.get("params_total_pruned_pct")

    macs_conv_before = _safe_get(
        baseline, "macs_conv_per_image", "macs_total_per_image"
    )
    macs_conv_after = _safe_get(
        final, "macs_conv_per_image", "macs_total_per_image"
    )

    mac_ratio_conv = _safe_get(ratios, "mac_ratio_conv", "mac_ratio_total")
    if mac_ratio_conv is None and macs_conv_before and macs_conv_after:
        mac_ratio_conv = float(macs_conv_after) / float(macs_conv_before)

    # Latency and speedup
    lat_base = _safe_get(baseline, "latency_ms_per_sample", "latency_ms")
    lat_final = _safe_get(final, "latency_ms_per_sample", "latency_ms")

    latency_speedup = ratios.get("latency_speedup")
    if latency_speedup is None and lat_base and lat_final:
        latency_speedup = float(lat_base) / float(lat_final)

    total_runtime_s = _safe_get(timing, "total_s", "total_time_s")

    row: Dict[str, Any] = {
        "run_id": meta["run_id"],
        "approach": meta["approach"],
        "backbone": meta["backbone"],
        "dataset": meta["dataset"],
        "floors": meta["floors"],
        "acc_base": acc_base,
        "acc_final": acc_final,
        "d_overall_pp": d_overall,
        "acc0_base": acc0_base,
        "acc0_final": acc0_final,
        "d0_pp": d0,
        "acc1_base": acc1_base,
        "acc1_final": acc1_final,
        "d1_pp": d1,
        "params_before": params_before,
        "params_after": params_after,
        "params_pruned_pct": params_pruned_pct,
        "macs_conv_before": macs_conv_before,
        "macs_conv_after": macs_conv_after,
        "mac_ratio_conv": mac_ratio_conv,
        "lat_ms_before": lat_base,
        "lat_ms_after": lat_final,
        "latency_speedup": latency_speedup,
        "total_runtime_s": total_runtime_s,
        "guard_cum_acc_max": guards.get("cum_acc_max"),
        "guard_cum_class_rel_max": guards.get("cum_class_rel_max"),
        "guard_step_acc_max": guards.get("step_acc_max"),
        "guard_step_class_rel_max": guards.get("step_class_rel_max"),
    }
    return row


def _find_summary_files(root_dir: str) -> List[str]:
    """
    Recursively find all JSON files under root_dir whose filename contains 'summary'.
    """
    out: List[str] = []
    for r, _dirs, files in os.walk(root_dir):
        for name in files:
            if not name.endswith(".json"):
                continue
            if "summary" not in name:
                continue
            out.append(os.path.join(r, name))
    return sorted(out)


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Aggregate pruning experiment summaries into a single CSV "
            "(e.g., canonical_runs.csv or all_runs.csv)."
        )
    )
    parser.add_argument(
        "--input-dir",
        required=True,
        help="Directory containing summary JSON files (e.g., canonical_summaries or all_summaries).",
    )
    parser.add_argument(
        "--output-csv",
        required=True,
        help="Path to output CSV (e.g., experiment_results_full_runs/canonical_runs.csv).",
    )
    args = parser.parse_args()

    input_dir = os.path.abspath(args.input_dir)
    out_csv = os.path.abspath(args.output_csv)

    if not os.path.isdir(input_dir):
        raise SystemExit(f"Input directory does not exist: {input_dir}")

    files = _find_summary_files(input_dir)
    if not files:
        raise SystemExit(f"No summary JSON files found under {input_dir}")

    rows: List[Dict[str, Any]] = []
    for path in files:
        with open(path, "r") as f:
            blob = json.load(f)
        meta = _infer_meta_from_path(path, blob)
        row = _extract_row(meta, blob)
        rows.append(row)

    fieldnames = [
        "run_id",
        "approach",
        "backbone",
        "dataset",
        "floors",
        "acc_base",
        "acc_final",
        "d_overall_pp",
        "acc0_base",
        "acc0_final",
        "d0_pp",
        "acc1_base",
        "acc1_final",
        "d1_pp",
        "params_before",
        "params_after",
        "params_pruned_pct",
        "macs_conv_before",
        "macs_conv_after",
        "mac_ratio_conv",
        "lat_ms_before",
        "lat_ms_after",
        "latency_speedup",
        "total_runtime_s",
        "guard_cum_acc_max",
        "guard_cum_class_rel_max",
        "guard_step_acc_max",
        "guard_step_class_rel_max",
    ]

    os.makedirs(os.path.dirname(out_csv), exist_ok=True)
    with open(out_csv, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for r in rows:
            writer.writerow(r)

    print(f"Wrote {len(rows)} runs to {out_csv}")


if __name__ == "__main__":
    main()

