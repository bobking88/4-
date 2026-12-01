"""Summarize frozen metadata and re-layout archived diagnostic aggregates only."""

from collections import Counter, defaultdict
import csv
import hashlib
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D


ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[2]
OUT = ROOT / "dataset_materials_20261130"
MANIFEST = REPO / "数据集/dataset_final_v1/dataset_split_manifest_v1_0.csv"
MASTER = REPO / "数据集/dataset_audit/dataset_master_manifest.csv"
DIAGNOSTICS = REPO / "outputs/business_metrics/rsg_hrgv/gate_reliability"
ROLES = (
    ("target_mineral", "T"),
    ("ti_bearing_negative", "Ti"),
    ("gangue_negative", "G"),
    ("metallic_hard_negative", "Met"),
)


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dataset_table():
    records = read_csv(MANIFEST)
    master = read_csv(MASTER)
    assert len(records) == 8529
    assert len({r["image_id"] for r in records}) == len(records)
    species_roles = defaultdict(set)
    counts = Counter()
    group_splits = defaultdict(set)
    photo_splits = defaultdict(set)
    for record in records:
        role, species, split = (record[k] for k in ("four_class_label", "mineral_label", "split"))
        assert split in ("train", "val", "test")
        species_roles[species].add(role)
        counts[role, species, split] += 1
        group_splits[record["split_group_id"]].add(split)
        photo_splits[record["mindat_photo_id"]].add(split)
    assert len(species_roles) == 17 and all(len(v) == 1 for v in species_roles.values())
    assert all(len(v) == 1 for v in group_splits.values())
    assert all(len(v) == 1 for v in photo_splits.values())
    assert Counter(r["split"] for r in records) == {"train": 5961, "val": 1284, "test": 1284}
    rows = []
    for role, code in ROLES:
        for species in sorted(s for s, roles in species_roles.items() if role in roles):
            values = [counts[role, species, split] for split in ("train", "val", "test")]
            rows.append([code, species, *values, sum(values)])
    header = ["Role", "Mineral label", "Train", "Validation", "Test", "Total"]
    with (OUT / "dataset_counts.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(header)
        writer.writerows(rows)
    lines = ["| " + " | ".join(header) + " |", "|---|---|---:|---:|---:|---:|"]
    lines += ["| " + " | ".join(map(str, row)) + " |" for row in rows]
    lines += ["| All | 17 labels | 5961 | 1284 | 1284 | 8529 |"]
    (OUT / "dataset_table.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    raw_titanomagnetite = sum(r["mineral_label"] == "titanomagnetite" for r in master)
    final_titanomagnetite = sum(r["mineral_label"] == "titanomagnetite" for r in records)
    assert (raw_titanomagnetite, final_titanomagnetite) == (35, 23)
    return {
        "images": len(records), "mineral_labels": len(species_roles),
        "by_role": dict(Counter(r["four_class_label"] for r in records)),
        "by_split": dict(Counter(r["split"] for r in records)),
        "titanomagnetite_catalogued": raw_titanomagnetite,
        "titanomagnetite_final": final_titanomagnetite,
        "group_leakage_count": sum(len(v) > 1 for v in group_splits.values()),
        "photo_id_leakage_count": sum(len(v) > 1 for v in photo_splits.values()),
        "sample_plate": "deferred_by_user: no publication authorization; no photos read or republished",
    }


def mechanism_figure():
    paths = [DIAGNOSTICS / name for name in ("b1_local_bound_strata.csv", "b2_margin_strata.csv")]
    inputs = [read_csv(path) for path in paths]
    for path in paths:
        (OUT / path.name).write_bytes(path.read_bytes())
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 8, "axes.titlesize": 9,
        "axes.spines.top": False, "axes.spines.right": False,
        "svg.fonttype": "none", "pdf.fonttype": 42,
    })
    fig, axes = plt.subplots(1, 2, figsize=(17.2 / 2.54, 9.8 / 2.54))
    fig.subplots_adjust(left=0.10, right=0.96, top=0.87, bottom=0.32, wspace=0.34)
    protocols = [
        ("fixed", "Fixed split", "#287E8F"),
        ("photographer_holdout", "Photographer holdout", "#B75F49"),
        ("resnet50_portability", "ResNet50", "#615E8C"),
    ]
    fields = [("mean_routing_regret_nll", "mean_b1_local_bound"),
              ("mean_soft_hard_deviation", "mean_b2_bound")]
    plotted = []
    for axis, source, pair in zip(axes, inputs, fields):
        for protocol, label, color in protocols:
            rows = sorted((r for r in source if r["protocol"] == protocol), key=lambda r: r["stratum"])
            assert [r["stratum"] for r in rows] == ["T1", "T2", "T3"]
            for field, style, marker in zip(pair, ("-", "--"), ("o", "s")):
                values = [float(r[field]) for r in rows]
                axis.plot([0, 1, 2], values, linestyle=style, marker=marker, color=color,
                          linewidth=1.2, markersize=3.5, markerfacecolor=color if style == "-" else "white")
                plotted.append({"protocol": protocol, "field": field, "values": values})
        axis.set_xticks([0, 1, 2], ["Lower\nthird", "Middle\nthird", "Upper\nthird"])
        axis.tick_params(axis="x", labelsize=7)
        axis.grid(axis="y", color="#DDE1E4", linewidth=0.6)
        axis.set_axisbelow(True)
    axes[0].set_yscale("log")
    axes[0].set_ylabel("Mean regret / local upper bound (nat)")
    axes[0].set_xlabel("Ranked by local upper bound")
    axes[0].set_title("a  Regret and local bound (T1)", loc="left", fontweight="bold")
    axes[1].set_ylim(0, 1.05)
    axes[1].set_ylabel("Mean target deviation / upper bound")
    axes[1].set_xlabel(r"Ranked by $|\log a-\log b|$")
    axes[1].set_title("b  Soft-target deviation (T2)", loc="left", fontweight="bold")
    protocol_handles = [Line2D([0], [0], color=color, linewidth=1.5, label=label)
                        for _, label, color in protocols]
    style_handles = [Line2D([0], [0], color="#333333", marker="o", linewidth=1.2, markersize=3.5,
                           label="Observed quantity"),
                     Line2D([0], [0], color="#333333", marker="s", markerfacecolor="white",
                            linestyle="--", linewidth=1.2, markersize=3.5, label="Analytical upper bound")]
    fig.legend(handles=protocol_handles, loc="lower center", bbox_to_anchor=(0.5, 0.105),
               ncol=3, frameon=False, fontsize=7.5)
    fig.legend(handles=style_handles, loc="lower center", bbox_to_anchor=(0.5, 0.035),
               ncol=2, frameon=False, fontsize=7.5)
    fig.canvas.draw()
    for suffix in ("png", "pdf", "svg"):
        fig.savefig(OUT / f"rsg_mechanism_diagnostics.{suffix}", dpi=400)
    svg = OUT / "rsg_mechanism_diagnostics.svg"
    svg.write_text("\n".join(line.rstrip() for line in svg.read_text(encoding="utf-8").splitlines()) + "\n", encoding="utf-8")
    plt.close(fig)
    return {"width_cm": 17.2, "height_cm": 9.8, "base_font_pt": 8,
            "source_rows": [len(source) for source in inputs], "plotted_series": plotted,
            "claim": "Archived descriptive strata illustrate conditional T1/T2 bounds, not new performance evidence",
            "aggregation": "Existing protocol-level strata means; no new grouping, estimates, intervals or model replay"}


def main():
    OUT.mkdir(exist_ok=True)
    paths = [MANIFEST, MASTER, DIAGNOSTICS / "b1_local_bound_strata.csv", DIAGNOSTICS / "b2_margin_strata.csv"]
    before = {path.relative_to(REPO).as_posix(): sha(path) for path in paths}
    evidence = {"input_sha256": before, "dataset": dataset_table(), "figure": mechanism_figure()}
    assert before == {path.relative_to(REPO).as_posix(): sha(path) for path in paths}
    evidence["scope"] = "Metadata counting and archived-aggregate drawing only; no images, predictions, weights or model imports"
    (OUT / "source_evidence.json").write_text(json.dumps(evidence, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({"dataset": evidence["dataset"], "figure_source_rows": evidence["figure"]["source_rows"]}, indent=2))


if __name__ == "__main__":
    main()
