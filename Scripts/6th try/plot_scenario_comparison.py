"""Generate Subbab 5.9 bar charts comparing the best non-collapsed model's
Balanced Accuracy, Accuracy, and Macro F1-Score across all 5 scenarios x 3 pipeline variants:
  1. Dasar (TEMP 1/60 Hz, 90% overlap)
  2. Interpolasi TEMP (TEMP 1/30 Hz, 90% overlap)
  3. Interpolasi TEMP + 50% Window Shift (TEMP 1/30 Hz, 50% overlap)
"""

import csv
import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[2]
MODELS_ROOT = REPO_ROOT / "Models" / "6th try"
EVAL_ROOT = REPO_ROOT / "Data" / "Primary Data" / "Evaluation"
OUT_DIR = REPO_ROOT / "Scripts" / "6th try"

ALLOWED_MODELS = {
    "Random Forest (max_depth=4)": "RF",
    "Random Forest": "RF",
    "SVM": "SVM",
    "SVM (RBF)": "SVM",
    "XGBoost": "XGB",
    "KNN": "k-NN",
    "LDA": "LDA",
}

METRICS = [
    {
        "key": "balanced_acc",
        "title": "Balanced Accuracy",
        "wesad_col": "Pooled Balanced Acc",
        "wesad_loso_key": "balanced_accuracy",
        "primary_col": "Balanced accuracy",
        "out_file": "scenario_comparison_balanced_acc.png",
        "show_chance_line": True,
    },
    {
        "key": "accuracy",
        "title": "Accuracy",
        "wesad_col": "Pooled Accuracy",
        "wesad_loso_key": "accuracy",
        "primary_col": "Accuracy",
        "out_file": "scenario_comparison_accuracy.png",
        "show_chance_line": True,
    },
    {
        "key": "macro_f1",
        "title": "Macro F1-Score",
        "wesad_col": "Pooled Macro F1",
        "wesad_loso_key": "f1_macro",
        "primary_col": "Macro F1",
        "out_file": "scenario_comparison_macro_f1.png",
        "show_chance_line": False,
    },
]


def best_wesad_loso(model_dirs: dict[str, Path], metric: dict) -> tuple[str, float]:
    """Return (label, score) of the best non-collapsed Scheme B model for the given metric."""
    best_label = ""
    best_score = -1.0
    col = metric["wesad_col"]
    loso_key = metric["wesad_loso_key"]
    for tag, d in model_dirs.items():
        summary_path = d / "evaluation_summary.json"
        if summary_path.is_file():
            data = json.loads(summary_path.read_text(encoding="utf-8"))
            for row in data.get("validation_scheme_b", []):
                raw_name = row.get("Model", "")
                short = ALLOWED_MODELS.get(raw_name)
                if not short:
                    continue
                bal = float(row["Pooled Balanced Acc"])
                if abs(bal - 0.5) < 1e-4:
                    continue
                score = float(row[col])
                if score > best_score:
                    best_score = score
                    best_label = f"{short} ({tag})" if tag else short
        else:
            loso_path = d / "per_subject_loso_results.json"
            if not loso_path.is_file():
                continue
            data = json.loads(loso_path.read_text(encoding="utf-8"))
            for raw_name, val in data.items():
                short = ALLOWED_MODELS.get(raw_name)
                if not short:
                    continue
                if isinstance(val, dict):
                    rows = list(val.values())
                elif isinstance(val, list):
                    rows = val
                else:
                    rows = []
                bals = [float(r["balanced_accuracy"]) for r in rows if isinstance(r, dict) and "balanced_accuracy" in r]
                scores = [float(r[loso_key]) for r in rows if isinstance(r, dict) and loso_key in r]
                if not bals or not scores:
                    continue
                if abs(float(np.mean(bals)) - 0.5) < 1e-4:
                    continue
                score = float(np.mean(scores))
                if score > best_score:
                    best_score = score
                    best_label = f"{short} ({tag})" if tag else short
    return best_label, best_score


def best_primary_window(eval_dirs: dict[str, Path], metric: dict, target: str = "STAI-6") -> tuple[str, float]:
    """Return (label, score) of the best non-collapsed primary model for the given metric."""
    best_label = ""
    best_score = -1.0
    col = metric["primary_col"]
    for tag, d in eval_dirs.items():
        csv_path = d / "all_model_evaluation_metrics.csv"
        if not csv_path.is_file():
            continue
        with open(csv_path, encoding="utf-8") as f:
            for row in csv.DictReader(f):
                if row["Target"] != target:
                    continue
                if row["Evaluation level"] != "Window-level":
                    continue
                if row["Phase group"] != "All phases":
                    continue
                short = ALLOWED_MODELS.get(row["Model"])
                if not short:
                    continue
                bal = float(row["Balanced accuracy"])
                if abs(bal - 0.5) < 1e-4:
                    continue
                score = float(row[col])
                if score > best_score:
                    best_score = score
                    best_label = f"{short} ({tag})" if tag else short
    return best_label, best_score


def plot_metric(metric: dict) -> None:
    scenarios = [
        "Skenario 1\n(WESAD Lengkap)",
        "Skenario 2\n(WESAD Irisan)",
        "Skenario 3\n(WESAD Minimum)",
        "Skenario 4\n(Primer 61f)",
        "Skenario 5\n(Primer Minimum)",
    ]
    variants = [
        "Dasar (1/60 Hz)",
        "Interpolasi TEMP (1/30 Hz)",
        "TEMP 1/30 Hz + 50% Shift",
    ]

    results: dict[str, list[tuple[str, float]]] = {
        variants[0]: [
            best_wesad_loso({"": MODELS_ROOT / "2class" / "Full_sensor_modals"}, metric),
            best_wesad_loso({"": MODELS_ROOT / "2class" / "Sliced_sensor_modals"}, metric),
            best_wesad_loso({
                "C": MODELS_ROOT / "2class" / "Minimum_sensor_modals" / "eda_temp",
                "D": MODELS_ROOT / "2class" / "Minimum_sensor_modals" / "acc_temp",
                "E": MODELS_ROOT / "2class" / "Minimum_sensor_modals",
            }, metric),
            best_primary_window({"": EVAL_ROOT}, metric),
            best_primary_window({
                "C": EVAL_ROOT / "C_EDA_TEMP_1_60",
                "D": EVAL_ROOT / "D_ACC_TEMP_1_60",
                "E": EVAL_ROOT / "E_ACC_EDA_1_60",
            }, metric),
        ],
        variants[1]: [
            best_wesad_loso({"": MODELS_ROOT / "2class" / "Full_sensor_modals"}, metric),
            best_wesad_loso({"": MODELS_ROOT / "2class_F_S" / "Sliced_sensor_modals_TEMP_1_30"}, metric),
            best_wesad_loso({
                "C": MODELS_ROOT / "2class_F_S" / "Minimum_sensor_modals_TEMP_1_30" / "C_eda_temp",
                "D": MODELS_ROOT / "2class_F_S" / "Minimum_sensor_modals_TEMP_1_30" / "D_acc_temp",
                "E": MODELS_ROOT / "2class_F_S" / "Minimum_sensor_modals_TEMP_1_30" / "E_acc_eda",
            }, metric),
            best_primary_window({"": EVAL_ROOT / "TEMP_1_30"}, metric),
            best_primary_window({
                "C": EVAL_ROOT / "C_EDA_TEMP_1_30",
                "D": EVAL_ROOT / "D_ACC_TEMP_1_30",
                "E": EVAL_ROOT / "E_ACC_EDA_1_30",
            }, metric),
        ],
        variants[2]: [
            best_wesad_loso({"": MODELS_ROOT / "2class_window_shift_50" / "Full_sensor_modals"}, metric),
            best_wesad_loso({"": MODELS_ROOT / "2class_window_shift_50" / "Sliced_sensor_modals_TEMP_1_30_WINDOW_SHIFT_50"}, metric),
            best_wesad_loso({
                "C": MODELS_ROOT / "2class_window_shift_50" / "Minimum_sensor_modals_TEMP_1_30_WINDOW_SHIFT_50" / "C_eda_temp",
                "D": MODELS_ROOT / "2class_window_shift_50" / "Minimum_sensor_modals_TEMP_1_30_WINDOW_SHIFT_50" / "D_acc_temp",
                "E": MODELS_ROOT / "2class_window_shift_50" / "Minimum_sensor_modals_TEMP_1_30_WINDOW_SHIFT_50" / "E_acc_eda",
            }, metric),
            best_primary_window({"": EVAL_ROOT / "TEMP_1_30_WINDOW_SHIFT_50"}, metric),
            best_primary_window({
                "C": EVAL_ROOT / "C_EDA_TEMP_1_30_WINDOW_SHIFT_50",
                "D": EVAL_ROOT / "D_ACC_TEMP_1_30_WINDOW_SHIFT_50",
                "E": EVAL_ROOT / "E_ACC_EDA_1_30_WINDOW_SHIFT_50",
            }, metric),
        ],
    }

    print(f"\n=== Best Non-Collapsed Model ({metric['title']}) ===")
    for s_idx, s_name in enumerate(scenarios):
        clean_s = s_name.replace("\n", " ")
        print(f"  {clean_s}:")
        for v in variants:
            lbl, val = results[v][s_idx]
            print(f"    {v:<28}: {val:.4f}  [{lbl}]")

    x = np.arange(len(scenarios))
    width = 0.26
    colors = ["#4C78A8", "#F58518", "#54A24B"]

    fig, ax = plt.subplots(figsize=(13.5, 6.5), dpi=160)
    for i, v in enumerate(variants):
        vals = [item[1] for item in results[v]]
        labels = [item[0] for item in results[v]]
        offset = (i - 1) * width
        bars = ax.bar(x + offset, vals, width, label=v, color=colors[i], edgecolor="white", linewidth=0.7)
        for bar, val, lbl in zip(bars, vals, labels):
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                val + 0.012,
                f"{val:.3f}\n{lbl}",
                ha="center",
                va="bottom",
                fontsize=7.3,
                fontweight="bold",
                color="#1f2937",
            )

    if metric["show_chance_line"]:
        ax.axhline(0.5, color="#DC2626", linestyle="--", linewidth=1.1, label="Peluang Acak / Collapse (0,50)")
    ax.set_ylabel(metric["title"], fontsize=11, fontweight="bold")
    ax.set_title(
        f"Perbandingan {metric['title']} Model Terbaik (Non-Collapse)\n"
        "pada Skenario 1–5 Lintas Tiga Varian Pipeline\n"
        "(Skenario 1–3: Scheme B 15-Fold LOSO | Skenario 4–5: Window-Level STAI-6)",
        fontsize=12,
        fontweight="bold",
        pad=14,
    )
    ax.set_xticks(x)
    ax.set_xticklabels(scenarios, fontsize=9.5)
    ax.set_ylim(0.0, 0.92)
    ax.grid(axis="y", linestyle=":", alpha=0.6)
    ax.set_axisbelow(True)
    ax.legend(loc="upper right", frameon=True, fontsize=9)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    out_path = OUT_DIR / metric["out_file"]
    plt.tight_layout()
    fig.savefig(out_path, dpi=160, bbox_inches="tight")
    plt.close(fig)
    print(f"  -> Saved chart to: {out_path}")


def main() -> None:
    for metric in METRICS:
        plot_metric(metric)


if __name__ == "__main__":
    main()
