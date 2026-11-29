"""Lay out the archived R1-R12 graph; no data or model modules are loaded."""

from pathlib import Path
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch


OUT = Path(__file__).resolve().parent / "figures_20261126"
INK = "#263238"
EXPERT, GATE, VERIFY, TRAIN = "#E6EEF2", "#E4F1EC", "#F3E6EA", "#F0F0F0"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 8,
    "mathtext.fontset": "dejavusans", "svg.fonttype": "none",
    "pdf.fonttype": 42, "svg.hashsalt": "rsg-submission-20261126",
})


def canvas(height):
    fig = plt.figure(figsize=(172 / 25.4, height / 25.4), facecolor="white")
    ax = fig.add_axes([.015, .025, .97, .95])
    ax.set(xlim=(-1, 101), ylim=(0, 103))
    ax.axis("off")
    return fig, ax, []


def box(ax, records, x, y, w, h, text, color, size=8):
    patch = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.12,rounding_size=0.6",
                          linewidth=.7, edgecolor=INK, facecolor=color, zorder=2)
    ax.add_patch(patch)
    label = ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
                    fontsize=size, color=INK, linespacing=1.3, zorder=3)
    records.append((patch, label))


def arrow(ax, points, dashed=False):
    style = (0, (3, 2)) if dashed else "-"
    for a, b in zip(points[:-2], points[1:-1]):
        ax.add_line(Line2D([a[0], b[0]], [a[1], b[1]], color=INK, lw=.8, ls=style))
    ax.add_patch(FancyArrowPatch(points[-2], points[-1], arrowstyle="-|>",
                                mutation_scale=7, lw=.8, color=INK, linestyle=style))


def export(fig, records, name):
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    for patch, label in records:
        p, t = patch.get_window_extent(renderer), label.get_window_extent(renderer)
        assert p.x0 <= t.x0 and t.x1 <= p.x1 and p.y0 <= t.y0 and t.y1 <= p.y1, label.get_text()
    for suffix in ("png", "svg", "pdf"):
        metadata = {"Creator": "RSG manuscript graph layout"}
        if suffix == "svg":
            metadata["Date"] = None
        if suffix == "pdf":
            metadata.update(CreationDate=None, ModDate=None)
        fig.savefig(OUT / f"{name}.{suffix}", dpi=400, metadata=metadata)
    plt.close(fig)
    return {"name": name, "boxes": len(records), "minimum_label_pt": 8, "width_mm": 172}


def main():
    OUT.mkdir(exist_ok=True)
    fig, ax, rec = canvas(135)
    box(ax, rec, 0, 85, 12, 10, "RGB\n$x$", TRAIN)
    box(ax, rec, 16, 81, 25, 18, "EfficientNet-B0\nGlobal avg. pool\n$h\\in\\mathbb{R}^{1280}$  [R1]", EXPERT)
    box(ax, rec, 46, 85, 15, 10, "Dropout\n$\\widetilde h$  [R1]", EXPERT)
    box(ax, rec, 67, 90, 31, 10, "Direct role head [R2]\nAffine + softmax: $p_d\\in\\mathbb{R}^{4}$", EXPERT)
    box(ax, rec, 67, 75, 31, 10, "Species head [R2]\nAffine + softmax: $p_s\\in\\mathbb{R}^{17}$", EXPERT)
    box(ax, rec, 67, 61, 31, 10, "Fixed mapping $A_{4\\times17}$\n$p_m=Ap_s$  [R3]", EXPERT)
    arrow(ax, [(12,90),(16,90)])
    arrow(ax, [(41,90),(46,90)])
    arrow(ax, [(61,90),(64,90),(64,95),(67,95)])
    arrow(ax, [(61,90),(64,90),(64,80),(67,80)])
    arrow(ax, [(82.5,75),(82.5,71)])
    box(ax, rec, 0, 39, 38, 19, "Reuse $h,p_d,p_m$\n$z=[h,\\bar H(p_d),\\bar H(p_m),D_{JS}]$\nFull-input stop-gradient: sg($z$)\n[R4]", GATE)
    box(ax, rec, 43, 39, 22, 19, "Gate [R4]\n$1283\\to128\\to1$\nReLU / Dropout(0.10)\n$g=\\sigma(G_\\phi(\\mathrm{sg}(z)))$", GATE)
    box(ax, rec, 70, 39, 28, 19, "Convex fusion [R5]\n$p_f=gp_d+(1-g)p_m$\n$g$: direct-role weight", GATE)
    arrow(ax, [(38,48.5),(43,48.5)])
    arrow(ax, [(65,48.5),(70,48.5)])
    arrow(ax, [(98,95),(100,95),(100,48.5),(98,48.5)])
    arrow(ax, [(82.5,61),(82.5,58)])
    box(ax, rec, 0, 10, 35, 20, "Reuse $h$: two verifier heads\nAffine + softmax: $1280\\to2$\nTarget vs Ti / Target vs Met\nTarget scores $v_{Ti},v_{Met}$", VERIFY)
    box(ax, rec, 40, 10, 25, 20, "Neutral zone [R6]\n$c_k=[\\tau_k-v_k]_+/\\tau_k$\n$\\eta=\\beta_{Ti}c_{Ti}$\n$+\\;\\beta_{Met}c_{Met}$", VERIFY)
    box(ax, rec, 70, 10, 28, 20, "Target-odds correction\n$q\\propto(p_{f,T}e^{-\\eta},p_{f,\\neg T})$\nNormalize to four roles\n[R7, R8]", VERIFY)
    arrow(ax, [(35,20),(40,20)])
    arrow(ax, [(65,20),(70,20)])
    arrow(ax, [(84,39),(84,30)])
    ax.text(0, 3, "Named tensors are reused. No true label enters inference.", fontsize=8, color=INK)
    evidence = [export(fig, rec, "rsg_inference")]

    fig, ax, rec = canvas(88)
    box(ax, rec, 0, 60, 24, 33, "Reuse $p_d,p_m$\nTrue role $y$\n$\\ell_d=-\\log p_d(y)$\n$\\ell_m=-\\log p_m(y)$\n[R10]", TRAIN)
    box(ax, rec, 28, 60, 17, 33, "Expert loss gap\n$\\Delta=\\ell_m-\\ell_d$\n[R10]", TRAIN)
    box(ax, rec, 49, 60, 25, 33, "Soft target and weight\n$g^*=\\sigma(\\Delta/T_r)$\n$w=\\tanh(|\\Delta|/T_w)$\nsg($g^*$), sg($w$)\n[R11]", GATE)
    box(ax, rec, 78, 60, 20, 33, "Reuse gate $g$\nWeighted BCE\nNormalize by $\\sum_iw_i$\n$\\mathcal{L}_{reg}$  [R12]", GATE)
    arrow(ax, [(24,76.5),(28,76.5)], True)
    arrow(ax, [(45,76.5),(49,76.5)], True)
    arrow(ax, [(74,76.5),(78,76.5)], True)
    box(ax, rec, 0, 17, 35, 29, "Reuse $h$: contrast projection\n$1280\\to1280\\to128$\nReLU / L2 normalization\nRole labels define contrast pairs", TRAIN)
    box(ax, rec, 41, 17, 57, 29, "Joint objective; role and species labels [R9]\nRole + weighted direct/species/KL/verifier losses\n$+\\;\\lambda_{con}\\mathcal{L}_{contrast}+\\lambda_g\\mathcal{L}_{reg}$", TRAIN)
    arrow(ax, [(35,31.5),(41,31.5)], True)
    arrow(ax, [(88,60),(88,46)], True)
    ax.text(0, 6, "Dashed: training supervision. sg: stop-gradient; full gate input is detached in Figure 1.", fontsize=8, color=INK)
    evidence.append(export(fig, rec, "rsg_training"))
    (OUT / "layout_evidence.json").write_text(json.dumps(evidence, indent=2), encoding="utf-8")
    print(json.dumps(evidence))


if __name__ == "__main__":
    main()
