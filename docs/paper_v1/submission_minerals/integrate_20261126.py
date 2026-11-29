"""One-time, hash-guarded relocation of already archived manuscript sections."""

import hashlib
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def section(text, start, end):
    assert text.count(start) == text.count(end) == 1
    return text.split(start, 1)[1].split(end, 1)[0]


def main():
    main_path = ROOT / "manuscript_en.md"
    supp_path = ROOT / "supplementary_notes_en.md"
    for path, expected in (
        (main_path, "07fed4b95ff16153b69a1a18a5f19f10e82a8e5695f5c63e7cc96b85c2dce166"),
        (supp_path, "35b1a58664c7754d0e3711d1a4a2832685553a45107ad3f2ec9c2ffe4b8db637"),
    ):
        assert hashlib.sha256(path.read_bytes()).hexdigest() == expected, path
    paper = main_path.read_text(encoding="utf-8")
    supp = supp_path.read_text(encoding="utf-8")

    losses = section(supp, "## S1. Exact Batch Loss Definitions\n", "## S2. Supporting Conditional Properties")
    losses = losses.replace("### S1.1.", "#### 2.4.1.").replace("### S1.2.", "#### 2.4.2.").replace("### S1.3.", "#### 2.4.3.")
    losses = losses.replace("(S5)", "(Supplementary Note S2)")
    paper = paper.replace("For the true role $y$, define training-time expert losses and their difference:", losses.strip() + "\n\n#### 2.4.4. Regret Supervision\n\nFor the true role $y$, define training-time expert losses and their difference:")

    entropy = section(supp, "### S2.3. Soft Targets and Entropy Regularization\n", "### S2.4. Gradient Isolation and Selective Decisions")
    for old, new in {"S5": "T4", "S6": "T5", "S7": "T6", "S8": "T7"}.items():
        entropy = re.sub(r"\b" + old + r"\b", new, entropy)
    entropy = entropy.replace("[SRef1]", "[11]")
    marker = "### 2.5. Conditional Routing Analysis\n"
    paper = paper.replace(marker, marker + "\n#### 2.5.1. Entropy-Regularized Target and Its Surrogate\n" + entropy + "#### 2.5.2. Exact Routing Regret and Gradient Isolation\n")

    capacity = section(supp, "### S3.2. Fixed-Endpoint Classification Capacity\n", "## S4. Negative and Development Evidence")
    capacity = capacity.replace("\\tag{S15}", "\\tag{T8}")
    marker = "![Figure 2. Exact decomposition of routing regret.]"
    paper = paper.replace(marker, "#### 2.5.3. Classification Capacity of Fixed-Endpoint Fusion\n" + capacity + marker)

    counterexample = section(supp, "### S3.1. Population BCE Is Not Fused NLL\n", "### S3.2. Fixed-Endpoint Classification Capacity")
    for old, new in {"S10": "A1", "S11": "A2", "S12": "A3", "S13": "A4", "S14": "A5"}.items():
        counterexample = re.sub(r"\b" + old + r"\b", new, counterexample)
    paper = paper.replace("## References\n", "## Appendix A. Soft-Target BCE and Fused NLL Have Different Optima\n" + counterexample + "## References\n")

    # Reorder whole existing result blocks; preserve their numerical content.
    baseline = "### 3.5. Historical Baseline Context\n" + section(paper, "### 3.5. Historical Baseline Context\n", "## 4. Discussion")
    paper = paper.replace(baseline, "")
    paper = paper.replace("## 3. Results\n", "## 3. Results\n\n" + baseline)
    paper = re.sub(r"Table ([1-5])\b", lambda m: "Table " + {"1":"2", "2":"3", "3":"4", "4":"5", "5":"1"}[m[1]], paper)
    paper = paper.replace("Tables 1-3", "Tables 2-4").replace("Tables 2 and 3", "Tables 3 and 4")
    paper = re.sub(r"### 3\.([1-5])\.", lambda m: "### 3." + {"1":"2", "2":"3", "3":"4", "4":"5", "5":"1"}[m[1]] + ".", paper)
    paper = re.sub(r"Figure ([2-4])\b", lambda m: "Figure " + str(int(m[1]) + 1), paper)
    paper = paper.replace("Supplementary Note S3 gives", "Appendix A gives").replace("Supplementary Note S3 states", "Section 2.5.3 states")
    paper = paper.replace("Supplementary Note S4", "Supplementary Note S1").replace("Supplementary Note S5", "Supplementary Note S2").replace("Supplementary Note S6", "Supplementary Note S3")

    # The new citation first occurs in the target derivation, before Focal/AdamW.
    paper = paper.replace("Lin et al. [11]", "Lin et al. [12]").replace("Loshchilov and Hutter [12]", "Loshchilov and Hutter [13]")
    paper = paper.replace("11. Lin,", "12. Lin,").replace("12. Loshchilov,", "13. Loshchilov,")
    citation = "11. Niculae, V.; Blondel, M. A Regularized Framework for Sparse and Structured Neural Attention. *Advances in Neural Information Processing Systems* **2017**, *30*. https://proceedings.neurips.cc/paper_files/paper/2017/file/2d1b2a5ff364606ff041650887723470-Paper.pdf.\n"
    paper = paper.replace("12. Lin,", citation + "12. Lin,")

    supp = "# Supplementary Notes: Regret-Supervised Cross-Granularity Routing\n\n> Working supplement, integrated 26 November 2026. Mathematical definitions and proofs are in the main manuscript and its Appendix A. These notes retain supporting diagnostics and historical provenance; no new experiment or numerical recomputation is introduced.\n\n## S1. Negative and Development Evidence" + supp.split("## S4. Negative and Development Evidence", 1)[1]
    supp = re.sub(r"\bS5\b", "S2", supp)
    supp = re.sub(r"\bS6\b", "S3", supp)
    supp = supp.replace("Table 5", "Table 1").replace("main Table 1", "main Table 2").replace("rows in Table 1", "rows in Table 2")
    supp = re.sub(r"\bSRef2\b", "SRef1", supp)
    supp = re.sub(r"\bSRef3\b", "SRef2", supp)
    supp = re.sub(r"^SRef1\. Niculae,.*\n\n", "", supp, flags=re.M)
    supp = supp.replace("A self-contained journal supplement and a frozen public artifact inventory are still required.", "The supporting information is included here; the public artifact inventory still needs a frozen release identifier.")
    main_path.write_text(paper, encoding="utf-8")
    supp_path.write_text(supp, encoding="utf-8")
    print("Moved archived mathematics, reordered intact result blocks, and shortened supporting notes.")


if __name__ == "__main__":
    main()
