"""Plot archived confusion counts and paired effects; no model/data imports."""

import csv
import hashlib
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[2]
OUT = ROOT / "results_materials_20261202"
ROLES = ("target_mineral", "ti_bearing_negative", "gangue_negative", "metallic_hard_negative")
CODES = ("T", "Ti", "G", "Met")
PROTOCOLS = (
    ("fixed", "Fixed split", "rsg_controlled", (20260727, 20260728, 20260729), (251, 491, 366, 176)),
    ("holdout", "Photographer holdout", "rsg_source_holdout", (20260727, 20260729, 20260730), (211, 310, 224, 101)),
)
METHODS = (("hrgv_reference", "HRGV"), ("rsg_complete", "RSG"))
ABLATIONS = (
    ("rsg_hard_target", "Hard target"),
    ("rsg_unweighted", "No gap weights"),
    ("rsg_coupled_gate", "Coupled gradient"),
)
INPUT_HASHES = {}


def bind(path):
    INPUT_HASHES[path.relative_to(REPO).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    return path


def write_csv(name, header, rows):
    with (OUT / name).open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(header)
        writer.writerows(rows)


def export(fig, stem):
    # Keep the physical dimensions identical across formats; SVG text is editable.
    for suffix in ("png", "pdf", "svg"):
        path = OUT / f"{stem}.{suffix}"
        fig.savefig(path, dpi=600, facecolor="white")
        if suffix == "svg":
            path.write_text("\n".join(line.rstrip() for line in path.read_text(encoding="utf-8").splitlines()) + "\n", encoding="utf-8")
    plt.close(fig)


def confusion_figure():
    count_rows, mean_rows, panels = [], [], []
    fig = plt.figure(figsize=(170 / 25.4, 155 / 25.4))
    grid = fig.add_gridspec(2, 3, width_ratios=(1, 1, 0.055), left=.13, right=.91,
                           bottom=.095, top=.94, wspace=.34, hspace=.40)
    for p_index, (protocol, title, directory, seeds, support) in enumerate(PROTOCOLS):
        for m_index, (method, method_title) in enumerate(METHODS):
            values = []
            for seed in seeds:
                path = bind(REPO / "outputs/training" / directory / f"formal_{method}_seed{seed}" / "confusion_matrix.csv")
                with path.open(encoding="utf-8-sig", newline="") as handle:
                    rows = list(csv.reader(handle))
                assert rows[0] == ["actual/predicted", *ROLES]
                assert [r[0] for r in rows[1:]] == list(ROLES)
                counts = np.array([[int(v) for v in r[1:]] for r in rows[1:]])
                assert counts.shape == (4, 4) and (counts >= 0).all()
                assert np.array_equal(counts.sum(axis=1), support)
                values.append(100 * counts / counts.sum(axis=1, keepdims=True))
                count_rows.extend([protocol, method, seed, ROLES[i], ROLES[j], int(counts[i, j])]
                                  for i in range(4) for j in range(4))
            mean = np.mean(values, axis=0)
            assert np.allclose(mean.sum(axis=1), 100, atol=1e-12)
            mean_rows.extend([protocol, method, ROLES[i], ROLES[j], float(mean[i, j])]
                             for i in range(4) for j in range(4))
            ax = fig.add_subplot(grid[p_index, m_index])
            im = ax.imshow(mean, cmap="Blues", vmin=0, vmax=100)
            ax.set_xticks(range(4), CODES)
            ax.set_yticks(range(4), [f"{code} ({n})" for code, n in zip(CODES, support)] if m_index == 0 else CODES)
            ax.set_xlabel("Predicted role", labelpad=4)
            if m_index == 0:
                ax.set_ylabel("True role (n images)", labelpad=4)
            letter = "abcd"[2 * p_index + m_index]
            ax.set_title(f"{title}\n{method_title}", fontsize=8.5, pad=7)
            ax.text(-.12, 1.06, letter, transform=ax.transAxes, weight="bold", fontsize=10)
            ax.tick_params(length=0, pad=4)
            for i in range(4):
                for j in range(4):
                    ax.text(j, i, f"{mean[i, j]:.1f}", ha="center", va="center",
                            fontsize=8.2, color="white" if mean[i, j] >= 55 else "#172027")
            for spine in ax.spines.values():
                spine.set_visible(False)
            panels.append({"protocol": protocol, "method": method, "seeds": seeds,
                           "support_per_seed": support, "mean_row_percent": mean.tolist()})
    cax = fig.add_subplot(grid[:, 2])
    cb = fig.colorbar(im, cax=cax, ticks=(0, 20, 40, 60, 80, 100))
    cb.set_label("Mean row-normalized percentage", labelpad=6)
    cb.outline.set_visible(False)
    export(fig, "confusion_comparison")
    write_csv("confusion_counts.csv", ["protocol", "method", "seed", "true_role", "predicted_role", "count"], count_rows)
    write_csv("confusion_mean_percent.csv", ["protocol", "method", "true_role", "predicted_role", "mean_row_percent"], mean_rows)
    return panels


def ablation_figure():
    source_dir = REPO / "outputs/business_metrics/rsg_hrgv/theory_ablation"
    manifest = json.loads(bind(source_dir / "analysis_manifest.json").read_text(encoding="utf-8"))
    assert manifest["stage"] == "formal" and manifest["reference"] == "rsg_complete"
    assert manifest["seeds"] == ["20260727", "20260728", "20260729"]
    assert manifest["bootstrap_replicates"] == 2000
    records, rows = [], []
    for key, label in ABLATIONS:
        value = json.loads(bind(source_dir / f"paired_{key}_vs_rsg_complete.json").read_text(encoding="utf-8"))
        assert set(value["routing_regret"]["per_seed_difference"]) == set(manifest["seeds"])
        records.append((label, value))
    fig = plt.figure(figsize=(170 / 25.4, 77 / 25.4))
    grid = fig.add_gridspec(1, 2, left=.21, right=.98, bottom=.22, top=.77, wspace=.28)
    for index, (metric, scale, unit, heading, direction) in enumerate((
        ("routing_regret", 1, "nat", "Routing regret", "Negative favors replacement"),
        ("macro_f1", 100, "percentage points", "Macro F1", "Positive favors replacement"),
    )):
        ax = fig.add_subplot(grid[0, index])
        for y, (label, record) in enumerate(records):
            item = record[metric] if metric == "routing_regret" else record["classification"][metric]
            diff, low, high = [scale * item[k] for k in ("difference", "ci_low", "ci_high")]
            assert low <= diff <= high and item["bootstrap_replicates"] == 2000
            if metric == "macro_f1":
                assert abs(item["comparison_mean"] - item["baseline_mean"] - item["difference"]) < 1e-14
            ax.errorbar(diff, y, xerr=[[diff - low], [high - diff]], fmt="o", markersize=4,
                        color="#286a83", capsize=3, linewidth=1.2)
            rows.append([ABLATIONS[y][0], metric, unit, diff, low, high, 2000])
        ax.axvline(0, color="#777777", linewidth=.8, linestyle="--", zorder=0)
        ax.set_ylim(2.55, -.55)
        ax.set_yticks(range(3), [label for label, _ in records] if index == 0 else ["", "", ""])
        ax.tick_params(axis="y", length=0)
        ax.set_xlabel(f"Difference ({unit})")
        ax.set_title(heading, fontsize=9, weight="bold", pad=30)
        ax.text(.5, 1.12, direction, ha="center", transform=ax.transAxes, fontsize=7.3)
        ax.text(-.06, 1.27, "ab"[index], transform=ax.transAxes, weight="bold", fontsize=10)
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.set_xlim((-.012, .030) if index == 0 else (-4.5, 1.2))
        ax.set_xticks((-.01, 0, .01, .02, .03) if index == 0 else (-4, -3, -2, -1, 0, 1))
    export(fig, "rsg_mechanism_ablation")
    write_csv("ablation_effects.csv", ["replacement", "metric", "unit", "difference", "ci_low", "ci_high", "bootstrap_replicates"], rows)
    return {"difference_direction": "replacement minus complete RSG", "seeds": manifest["seeds"],
            "intervals": "Archived percentile 95% two-stage paired bootstrap, no new resampling",
            "values": [dict(zip(["replacement", "metric", "unit", "difference", "ci_low", "ci_high", "bootstrap_replicates"], row)) for row in rows]}


def main():
    OUT.mkdir(exist_ok=True)
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8,
                         "svg.fonttype": "none", "svg.hashsalt": "rsg-results-20261202",
                         "pdf.fonttype": 42, "axes.linewidth": .7})
    evidence = {"scope": "Archived aggregates only; no images, predictions, model loading or new experiments",
                "confusion": confusion_figure(), "ablation": ablation_figure(),
                "input_sha256": INPUT_HASHES, "matplotlib": matplotlib.__version__}
    evidence["export_sha256"] = {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                                for p in sorted(OUT.iterdir()) if p.suffix in (".csv", ".png", ".pdf", ".svg")}
    (OUT / "source_evidence.json").write_text(json.dumps(evidence, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"inputs": len(INPUT_HASHES), "panels": len(evidence["confusion"]),
                      "ablation_values": evidence["ablation"]["values"]}, indent=2))


if __name__ == "__main__":
    main()
