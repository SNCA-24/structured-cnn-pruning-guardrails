import csv
import os
from typing import Any, Dict, List


PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V2_CSV = os.path.join(
    PROJECT_ROOT, "experiment_results_full_runs", "experiment_summary_v2.csv"
)


def _load_v2_rows() -> List[Dict[str, Any]]:
    rows: List[Dict[str, Any]] = []
    with open(V2_CSV, "r") as f:
        reader = csv.DictReader(f)
        for r in reader:
            clean: Dict[str, Any] = {}
            for k, v in r.items():
                if v is None or v == "":
                    clean[k] = None
                    continue
                try:
                    clean[k] = float(v)
                except ValueError:
                    clean[k] = v
            rows.append(clean)
    return rows


def _pretty_labels(r: Dict[str, Any]) -> Dict[str, str]:
    approach = r["approach"]
    backbone = r["backbone"]
    dataset = r["dataset"]

    approach_label = "Local HC" if approach == "local" else "Global"
    if "cnn" in str(backbone):
        backbone_label = "5-CNN"
    else:
        backbone_label = "VGG16"
    dataset_label = "CelebA" if dataset == "celeba" else "CIFAR10"
    return {
        "approach": approach_label,
        "backbone": backbone_label,
        "dataset": dataset_label,
    }


def print_master_table_latex(rows: List[Dict[str, Any]]) -> None:
    print(
        "\\begin{table*}[t]\n"
        "  \\centering\n"
        "  \\caption{Summary of canonical pruning experiments. For each approach/backbone/dataset combination we report baseline and final overall accuracy, drops in overall and per-class accuracies (percentage points, pp), total parameter reduction, convolutional MAC ratio (after/before), and latency speedup. Values are derived from the updated master summary CSV.}\n"
        "  \\label{tab:master-comparison}\n"
        "  \\scriptsize\n"
        "  \\setlength{\\tabcolsep}{3pt}%\n"
        "  \\resizebox{\\textwidth}{!}{%\n"
        "  \\begin{tabular}{lllrrrrrrrr}\n"
        "    \\toprule\n"
        "    Approach & Backbone & Dataset &\n"
        "    Acc. before [\\%] & Acc. after [\\%] &\n"
        "    $\\Delta$ overall [pp] & $\\Delta$ max class [pp] &\n"
        "    Params pruned [\\%] & Conv MAC ratio & Latency speedup \\\\\n"
        "    \\midrule"
    )

    # Sort rows in consistent order
    order = [
        ("local", "cnn", "celeba"),
        ("local", "vgg16_bn", "celeba"),
        ("global", "cnn_v1", "celeba"),
        ("global", "cnn_v1", "cifar10"),
        ("global", "vgg16_bn", "celeba"),
        ("global", "vgg16_bn", "cifar10"),
    ]

    def key_fn(r: Dict[str, Any]):
        return order.index(
            (str(r["approach"]), str(r["backbone"]), str(r["dataset"]))
        )

    rows_sorted = sorted(rows, key=key_fn)

    for r in rows_sorted:
        labels = _pretty_labels(r)
        acc_b = 100.0 * float(r["acc_before"])
        acc_a = 100.0 * float(r["acc_after"])
        d_overall = float(r["overall_drop_pp"])
        d_max = float(r["max_class_drop_pp"])
        params_pct = float(r["params_removed_pct"])
        mac_ratio = float(r["mac_ratio_conv"])
        speed = float(r["latency_speedup"])

        line = (
            f"\n    {labels['approach']} & {labels['backbone']} & {labels['dataset']} & "
            f"{acc_b:.2f} & {acc_a:.2f} & "
            f"{d_overall:.2f} & {d_max:.2f} & "
            f"{params_pct:.1f} & {mac_ratio:.2f} & {speed:.2f} \\\\"
        )
        print(line)

    print(
        "\n    \\bottomrule\n"
        "  \\end{tabular}%\n"
        "  }\n"
        "\\end{table*}"
    )


def print_budget_table_latex(rows: List[Dict[str, Any]]) -> None:
    print(
        "\\begin{table}[t]\n"
        "  \\centering\n"
        "  \\caption{Guard rail budget usage for each canonical experiment. ``Overall budget used'' and ``Class budget used'' are percentages of the allowed drops (2 pp overall and 6 pp per class for CelebA; 3 pp and 9 pp for CIFAR10).}\n"
        "  \\label{tab:budget-usage}\n"
        "  \\scriptsize\n"
        "  \\setlength{\\tabcolsep}{2pt}%\n"
        "  \\resizebox{\\columnwidth}{!}{%\n"
        "  \\begin{tabular}{lcccc}\n"
        "    \\toprule\n"
        "    Experiment & Overall drop & Overall budget & Max class & Class budget \\\\\n"
        "               & [pp]         & used [\\%]      & drop [pp] & used [\\%]    \\\\\n"
        "    \\midrule"
    )

    # Same order as master table
    order = [
        ("local", "cnn", "celeba"),
        ("local", "vgg16_bn", "celeba"),
        ("global", "cnn_v1", "celeba"),
        ("global", "vgg16_bn", "celeba"),
        ("global", "cnn_v1", "cifar10"),
        ("global", "vgg16_bn", "cifar10"),
    ]

    def key_fn(r: Dict[str, Any]):
        return order.index(
            (str(r["approach"]), str(r["backbone"]), str(r["dataset"]))
        )

    rows_sorted = sorted(rows, key=key_fn)

    for r in rows_sorted:
        labels = _pretty_labels(r)
        dataset = str(r["dataset"])
        overall_drop = float(r["overall_drop_pp"])
        max_class_drop = float(r["max_class_drop_pp"])
        if dataset == "celeba":
            overall_budget = 2.0
            class_budget = 6.0
        else:
            overall_budget = 3.0
            class_budget = 9.0
        overall_used = 100.0 * overall_drop / overall_budget
        class_used = 100.0 * max_class_drop / class_budget

        exp_name = f"{labels['approach']}, {labels['backbone']}, {labels['dataset']}"
        line = (
            f"\n    {exp_name:<24} & {overall_drop:.2f} & {overall_used:.1f} & "
            f"{max_class_drop:.2f} & {class_used:.1f} \\\\"
        )
        print(line)

    print(
        "\n    \\bottomrule\n"
        "  \\end{tabular}%\n"
        "  }\n"
        "\\end{table}"
    )


def print_roi_table_latex(rows: List[Dict[str, Any]]) -> None:
    print(
        "\\begin{table}[t]\n"
        "  \\centering\n"
        "  \\caption{Economic ROI for Global pruning runs. ``Overhead'' is the one-time pruning cost in hours, ``Speedup'' is latency speedup after pruning, and ``Break-even'' is the number of full evaluation passes and equivalent number of evaluation images required to amortize the pruning overhead. $N_{\\text{eval}}$ is 19{,}867 for CelebA and 2{,}000 for CIFAR10.}\n"
        "  \\label{tab:roi}\n"
        "  \\scriptsize\n"
        "  \\setlength{\\tabcolsep}{2pt}%\n"
        "  \\resizebox{\\columnwidth}{!}{%\n"
        "  \\begin{tabular}{lcccc}\n"
        "    \\toprule\n"
        "    Experiment & Speedup & Overhead & Break-even & Break-even \\\\\n"
        "               &         & [h]      & passes     & images [M] \\\\\n"
        "    \\midrule"
    )

    # Only global runs, ordered by dataset/backbone
    globals_only = [r for r in rows if str(r["approach"]) == "global"]

    def key_fn(r: Dict[str, Any]):
        # CelebA first, CIFAR10 second; within each, 5-CNN then VGG16
        dataset = 0 if r["dataset"] == "celeba" else 1
        backbone = 0 if "cnn" in str(r["backbone"]) else 1
        return (dataset, backbone)

    rows_sorted = sorted(globals_only, key=key_fn)

    for r in rows_sorted:
        labels = _pretty_labels(r)
        dataset = str(r["dataset"])
        speed = float(r["latency_speedup"])
        overhead_s = float(r["optimization_overhead_s"])
        overhead_h = overhead_s / 3600.0
        base_eval = float(r["baseline_eval_s"])
        post_eval = float(r["post_eval_s"])
        delta_eval = max(1e-9, base_eval - post_eval)
        n_be = overhead_s / delta_eval
        eval_size = 19867 if dataset == "celeba" else 2000
        images_m = n_be * eval_size / 1e6

        exp_name = f"Global, {labels['backbone']}, {labels['dataset']}"
        line = (
            f"\n    {exp_name:<24} & {speed:.2f} & {overhead_h:.2f} & "
            f"{n_be:.0f} & {images_m:.2f} \\\\"
        )
        print(line)

    print(
        "\n    \\bottomrule\n"
        "  \\end{tabular}%\n"
        "  }\n"
        "\\end{table}"
    )


def make_figures(rows: List[Dict[str, Any]]) -> None:
    try:
        import matplotlib.pyplot as plt  # type: ignore
    except Exception:
        print("matplotlib not available, skipping figures.")
        return

    out_dir = os.path.join(PROJECT_ROOT, "figures")
    os.makedirs(out_dir, exist_ok=True)

    # Enforce a consistent ordering for all plots
    order = [
        ("local", "cnn", "celeba"),
        ("local", "vgg16_bn", "celeba"),
        ("global", "cnn_v1", "celeba"),
        ("global", "vgg16_bn", "celeba"),
        ("global", "cnn_v1", "cifar10"),
        ("global", "vgg16_bn", "cifar10"),
    ]

    def key_fn(r: Dict[str, Any]):
        return order.index(
            (str(r["approach"]), str(r["backbone"]), str(r["dataset"]))
        )

    rows_sorted = sorted(rows, key=key_fn)

    # Human-readable labels for all figures, consistent with per-class figure
    labels = []
    for r in rows_sorted:
        lab = _pretty_labels(r)
        labels.append(f"{lab['approach']}\n{lab['backbone']}\n{lab['dataset']}")

    # Figure 1: overall accuracy before vs after
    acc_base = [float(r["acc_before"]) for r in rows_sorted]
    acc_final = [float(r["acc_after"]) for r in rows_sorted]
    x = range(len(rows_sorted))
    width = 0.35
    plt.figure(figsize=(8, 4))
    plt.bar(
        [i - width / 2 for i in x],
        [100.0 * v for v in acc_base],
        width,
        label="Baseline",
    )
    plt.bar(
        [i + width / 2 for i in x],
        [100.0 * v for v in acc_final],
        width,
        label="Pruned",
    )
    # Keep labels straight and multi-line (approach/backbone/dataset),
    # matching the style used in the per-class delta figure.
    plt.xticks(list(x), labels, rotation=0, ha="center")
    plt.ylabel("Accuracy (%)")
    plt.title("Overall accuracy before vs after pruning (v2)")
    plt.legend()
    # Give extra bottom margin so multi-line labels stay inside the figure
    plt.tight_layout()
    plt.subplots_adjust(bottom=0.25)
    plt.savefig(os.path.join(out_dir, "fig_overall_acc.png"), dpi=200)
    plt.close()

    # Figure 3: params pruned vs latency speedup
    params_pruned = [float(r["params_removed_pct"]) for r in rows_sorted]
    speedup = [float(r["latency_speedup"]) for r in rows_sorted]
    plt.figure(figsize=(6, 4))
    plt.scatter(params_pruned, speedup)
    # Direct text annotations near each point for readability
    for pp, sp, lbl in zip(params_pruned, speedup, labels):
        plt.annotate(
            lbl,
            (pp, sp),
            fontsize=8,
            xytext=(3, 3),
            textcoords="offset points",
        )
    plt.xlabel("Params pruned (%)")
    plt.ylabel("Latency speedup (×)")
    plt.title("Params pruned vs latency speedup (v2)")
    plt.tight_layout()
    plt.savefig(os.path.join(out_dir, "fig_params_vs_speedup.png"), dpi=200)
    plt.close()

    # Figure 4: conv MAC ratio vs latency speedup
    mac_ratio = [float(r["mac_ratio_conv"]) for r in rows_sorted]
    plt.figure(figsize=(6, 4))
    plt.scatter(mac_ratio, speedup)
    # Direct text annotations near each point for readability
    for mr, sp, lbl in zip(mac_ratio, speedup, labels):
        plt.annotate(
            lbl,
            (mr, sp),
            fontsize=8,
            xytext=(3, 3),
            textcoords="offset points",
        )
    plt.xlabel("Conv MAC ratio (after/before)")
    plt.ylabel("Latency speedup (×)")
    plt.title("Conv MAC ratio vs latency speedup (v2)")
    plt.tight_layout()
    plt.savefig(os.path.join(out_dir, "fig_mac_ratio_vs_speedup.png"), dpi=200)
    plt.close()

    # Additional test figure: per-class deltas for all 6 runs (using canonical_runs.csv)
    try:
        import pandas as pd  # type: ignore

        canon_csv = os.path.join(
            PROJECT_ROOT, "experiment_results_full_runs", "canonical_runs.csv"
        )
        canon = pd.read_csv(canon_csv)
        # Enforce consistent ordering across 6 canonical runs
        order = [
            ("local", "cnn", "celeba"),
            ("local", "vgg", "celeba"),
            ("global", "cnn_v1", "celeba"),
            ("global", "vgg16_bn", "celeba"),
            ("global", "cnn_v1", "cifar10"),
            ("global", "vgg16_bn", "cifar10"),
        ]

        def key_fn(row):
            return order.index(
                (str(row["approach"]), str(row["backbone"]), str(row["dataset"]))
            )

        canon_sorted = canon.sort_values(
            by=["approach", "backbone", "dataset"], key=lambda col: col.map(str)
        )
        # Reorder explicitly using our key
        canon_sorted = canon_sorted.iloc[
            sorted(range(len(canon_sorted)), key=lambda i: key_fn(canon_sorted.iloc[i]))
        ]

        labels = []
        d0 = []
        d1 = []
        for _, r in canon_sorted.iterrows():
            app = "Local HC" if r["approach"] == "local" else "Global"
            if "cnn" in str(r["backbone"]):
                bb = "5-CNN"
            else:
                bb = "VGG16"
            ds = "CelebA" if r["dataset"] == "celeba" else "CIFAR10"
            labels.append(f"{app}\n{bb}\n{ds}")
            d0.append(100.0 * float(r["d0_pp"]))
            d1.append(100.0 * float(r["d1_pp"]))

        x = range(len(labels))
        width = 0.35
        plt.figure(figsize=(10, 4))
        plt.bar([i - width / 2 for i in x], d0, width, label="Class 0")
        plt.bar([i + width / 2 for i in x], d1, width, label="Class 1")
        plt.axhline(0.0, color="black", linewidth=0.8)
        plt.xticks(list(x), labels, rotation=0, ha="center")
        plt.ylabel("Δ accuracy (pp)")
        plt.title("Per-class accuracy change (all runs, test figure)")
        plt.legend()
        plt.tight_layout()
        plt.savefig(
            os.path.join(out_dir, "fig_per_class_delta_all.png"), dpi=200
        )
        plt.close()
    except Exception as e:
        print(f"Skipping per-class test figure due to error: {e}")

    print(f"Updated figures saved to {out_dir}")


def main() -> None:
    rows = _load_v2_rows()
    print("=== Updated master comparison table (LaTeX) ===")
    print_master_table_latex(rows)
    print("\n\n=== Updated guard-rail budget table (LaTeX) ===")
    print_budget_table_latex(rows)
    print("\n\n=== Updated ROI table (LaTeX) ===")
    print_roi_table_latex(rows)
    print("\nGenerating figures from experiment_summary_v2.csv ...")
    make_figures(rows)


if __name__ == "__main__":
    main()
