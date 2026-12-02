"""Static document checks only; never load scientific data or project modules."""

from collections import Counter
import argparse
import csv
import hashlib
import json
from pathlib import Path
import re
import subprocess

from docx import Document


ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[2]
BASE = "36d287bc3448f506516a5ef6b798b22e41ed0239"
GIT = r"C:\Program Files\Git\cmd\git.exe"


def old(name):
    path = (ROOT / name).relative_to(REPO).as_posix()
    return subprocess.check_output([GIT, "show", f"{BASE}:{path}"], cwd=REPO).decode("utf-8")


def equations(text):
    result = {}
    for block in re.findall(r"\$\$(.*?)\$\$", text, re.S):
        tag = re.search(r"\\tag\{([^}]+)\}", block)
        assert tag, block
        assert tag[1] not in result
        result[tag[1]] = re.sub(r"\s+", "", block[:tag.start()] + block[tag.end():])
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dataset-revision", action="store_true")
    parser.add_argument("--results-revision", action="store_true")
    args = parser.parse_args()
    dataset_revision = args.dataset_revision or args.results_revision
    output_dir = ROOT / ("word_results_20261202" if args.results_revision else "word_dataset_20261130" if dataset_revision else "word_integrated_20261126")
    paper = (ROOT / "manuscript_en.md").read_text(encoding="utf-8")
    supplement = (ROOT / "supplementary_notes_en.md").read_text(encoding="utf-8")
    original, original_supp = old("manuscript_en.md"), old("supplementary_notes_en.md")
    current, old_main_eq, old_supp_eq = equations(paper), equations(original), equations(original_supp)
    for tag, formula in old_main_eq.items():
        assert current[tag] == formula, tag
    for tag in ("R9a", "R9b", "R9c", "R9d", "R9e"):
        assert current[tag] == old_supp_eq[tag], tag
    mapping = {"S2":"R8a", "S5":"T4", "S6":"T5", "S7":"T6", "S8":"T7", "S15":"T8", "S10":"A1", "S11":"A2", "S12":"A3", "S13":"A4", "S14":"A5"}
    for source, destination in mapping.items():
        assert old_supp_eq[source] == current[destination], destination
    rows = lambda text: Counter(line for line in text.splitlines() if line.startswith("|") and line.endswith("|") and line.count("|") >= 4 and re.search(r"\d", line))
    result_text = paper.split("## 3. Results\n", 1)[1] if dataset_revision else paper
    assert rows(result_text) == rows(original), "Changed numeric result table"
    table_count = 6 if dataset_revision else 5
    figure_count = 8 if args.results_revision else table_count
    assert re.findall(r"\*\*Table (\d)\.", paper) == [str(n) for n in range(1, table_count + 1)]
    assert re.findall(r"\*\*Figure (\d)\.", paper) == [str(n) for n in range(1, figure_count + 1)]
    dataset_rows = []
    if dataset_revision:
        materials = ROOT / "dataset_materials_20261130"
        assert (materials / "dataset_table.md").read_text(encoding="utf-8").strip() in paper
        with (materials / "dataset_counts.csv").open(encoding="utf-8", newline="") as handle:
            dataset_rows = list(csv.reader(handle))
        dataset_rows.append(["All", "17 labels", "5961", "1284", "1284", "8529"])
        evidence = json.loads((materials / "source_evidence.json").read_text(encoding="utf-8"))
        for relative, expected in evidence["input_sha256"].items():
            assert hashlib.sha256((REPO / relative).read_bytes()).hexdigest() == expected, relative
        for name in ("b1_local_bound_strata.csv", "b2_margin_strata.csv"):
            assert (materials / name).read_bytes() == (REPO / "outputs/business_metrics/rsg_hrgv/gate_reliability" / name).read_bytes()
        assert "Main Table 2" in supplement and "main Table 3" in supplement
    result_figure_checks = {}
    if args.results_revision:
        materials = ROOT / "results_materials_20261202"
        evidence = json.loads((materials / "source_evidence.json").read_text(encoding="utf-8"))
        for relative, expected in evidence["input_sha256"].items():
            assert hashlib.sha256((REPO / relative).read_bytes()).hexdigest() == expected, relative
        for relative, expected in evidence["export_sha256"].items():
            assert hashlib.sha256((materials / relative).read_bytes()).hexdigest() == expected, relative
        expected_metrics = {
            ("fixed", "hrgv_reference"): [76.48, 72.38, 9.16, 11.55],
            ("fixed", "rsg_complete"): [76.45, 72.91, 8.42, 11.17],
            ("holdout", "hrgv_reference"): [71.20, 71.25, 12.69, 11.88],
            ("holdout", "rsg_complete"): [71.47, 72.04, 11.40, 14.19],
        }
        for panel in evidence["confusion"]:
            values, support = panel["mean_row_percent"], panel["support_per_seed"]
            assert all(abs(sum(row) - 100) < 1e-10 for row in values)
            actual = [sum(values[i][i] * support[i] for i in range(4)) / sum(support),
                      values[0][0], values[1][0], values[3][0]]
            key = (panel["protocol"], panel["method"])
            assert [round(v, 2) for v in actual] == expected_metrics[key], (key, actual)
        for value in evidence["ablation"]["values"]:
            path = REPO / "outputs/business_metrics/rsg_hrgv/theory_ablation" / f"paired_{value['replacement']}_vs_rsg_complete.json"
            source = json.loads(path.read_text(encoding="utf-8"))
            row = source["routing_regret"] if value["metric"] == "routing_regret" else source["classification"]["macro_f1"]
            scale = 1 if value["metric"] == "routing_regret" else 100
            for field in ("difference", "ci_low", "ci_high"):
                assert value[field] == row[field] * scale, (value, field)
        result_figure_checks = {"input_hashes": len(evidence["input_sha256"]), "export_hashes": len(evidence["export_sha256"]),
                               "confusion_panels_matching_tables_3_4": 4, "saved_effects_and_intervals": 6}
    body, references = paper.split("## References\n", 1)
    citations = list(dict.fromkeys(re.findall(r"\[(\d+)\]", body)))
    assert citations == [str(n) for n in range(1, 14)], citations
    assert re.findall(r"^(\d+)\. ", references, re.M) == citations
    assert "Supplementary Note S4" not in paper
    assert "S1-S6" not in paper
    assert len(current) == 31 and not equations(supplement)
    links = []
    for text in (paper, supplement):
        for target in re.findall(r"\]\(([^)]+)\)", text):
            if not target.startswith(("http", "#")):
                assert (ROOT / target).resolve().is_file(), target
                links.append(target)
    protected = {
        REPO / "docs/paper_v1/manuscript_core_draft.md": "88f45c8dd1d91249aadf65459cbbade5c032567bf4b36892a276ad4432375bf3",
    }
    report = "结题/基于深度学习的钒钛矿相关矿物图像识别方法研究_技术报告（正式版）.docx"
    archived_report_hash = "5c34b503034ad674563f68ba744996b267c307a83df624f4c9b9d0c39bd9774e"
    protected[REPO / report] = archived_report_hash
    workspace_report = REPO.parents[1] / report
    workspace_hash = hashlib.sha256(workspace_report.read_bytes()).hexdigest()
    if dataset_revision:
        # Preserve the independently updated workspace copy, not the old archive.
        assert workspace_hash == "df9ea27fa81a1f672b8169e7cfd4d31ff28ff24f6bceb699e421a2655ffc8cdc"
    else:
        protected[workspace_report] = archived_report_hash
    for path, expected in protected.items():
        assert hashlib.sha256(path.read_bytes()).hexdigest() == expected, path
    docs = {}
    for stem in ("manuscript_en", "supplementary_notes_en"):
        path = output_dir / (stem + ".docx")
        document = Document(path)
        display = document._element.xpath(".//m:oMathPara")
        expected_tags = list(current) if stem == "manuscript_en" else []
        extracted_tags = [re.findall(r"\(([A-Z]\d+[a-z]?)\)", "".join(p.itertext()))[-1] for p in display]
        assert extracted_tags == expected_tags, extracted_tags
        if stem == "manuscript_en":
            paragraphs = [p.text for p in document.paragraphs]
            assert any(p.startswith("Appendix A.") for p in paragraphs)
            assert len(document.tables) == table_count and len(document.inline_shapes) == figure_count
            if args.results_revision:
                captions = [p for p in document.paragraphs if re.match(r"^Figure \d+\.\s", p.text)]
                figure_mentions = [p for p in document.paragraphs if p.text.startswith("Figure ") and not re.match(r"^Figure \d+\.\s", p.text)]
                assert len(captions) == 8 and len(figure_mentions) >= 3
                assert all(run.font.size.pt == 9 for p in captions for run in p.runs)
                assert all(run.font.size is None or run.font.size.pt != 9 for p in figure_mentions for run in p.runs)
            if dataset_rows:
                assert [[c.text for c in row.cells] for row in document.tables[0].rows] == dataset_rows
        else:
            assert len(document.tables) == 4 and not document.inline_shapes
        build = json.loads((output_dir / "build_evidence.json").read_text(encoding="utf-8"))["documents"][stem]
        assert build["source_sha256"] == hashlib.sha256((ROOT / (stem + ".md")).read_bytes()).hexdigest()
        assert build["docx_sha256"] == hashlib.sha256(path.read_bytes()).hexdigest()
        docs[stem] = {"sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "display_equations": len(display), "figures": len(document.inline_shapes), "tables": len(document.tables)}
    result = {"base_commit": BASE, "dataset_revision": dataset_revision, "results_revision": args.results_revision, "result_figure_checks": result_figure_checks, "dataset_rows_checked": len(dataset_rows), "unchanged_old_main_equations": len(old_main_eq), "relocated_supplement_equations": len(mapping)+5, "unchanged_numeric_table_rows": sum(rows(result_text).values()), "local_links_checked": len(links), "protected_files_unchanged": len(protected), "references_in_order": citations, "documents": docs, "scope": "Document/metadata/archived-aggregate consistency only; no images, predictions, model loading or scientific recomputation; visual QA recorded separately"}
    result["workspace_report"] = {"observed_sha256": workspace_hash, "matches_old_archive": workspace_hash == archived_report_hash, "action": "Read-only identity check; independent workspace revision preserved, not overwritten"}
    output = output_dir / "static_checks.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
