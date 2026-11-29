"""Static document checks only; never load scientific data or project modules."""

from collections import Counter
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
    assert rows(paper) == rows(original), "Changed numeric result table"
    assert re.findall(r"\*\*Table (\d)\.", paper) == list("12345")
    assert re.findall(r"\*\*Figure (\d)\.", paper) == list("12345")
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
    for base in (REPO, REPO.parents[1]):
        protected[base / report] = "5c34b503034ad674563f68ba744996b267c307a83df624f4c9b9d0c39bd9774e"
    for path, expected in protected.items():
        assert hashlib.sha256(path.read_bytes()).hexdigest() == expected, path
    docs = {}
    for stem in ("manuscript_en", "supplementary_notes_en"):
        path = ROOT / "word_integrated_20261126" / (stem + ".docx")
        document = Document(path)
        display = document._element.xpath(".//m:oMathPara")
        expected_tags = list(current) if stem == "manuscript_en" else []
        extracted_tags = [re.findall(r"\(([A-Z]\d+[a-z]?)\)", "".join(p.itertext()))[-1] for p in display]
        assert extracted_tags == expected_tags, extracted_tags
        if stem == "manuscript_en":
            paragraphs = [p.text for p in document.paragraphs]
            assert any(p.startswith("Appendix A.") for p in paragraphs)
        docs[stem] = {"sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "display_equations": len(display), "figures": len(document.inline_shapes), "tables": len(document.tables)}
    result = {"base_commit": BASE, "unchanged_old_main_equations": len(old_main_eq), "relocated_supplement_equations": len(mapping)+5, "unchanged_numeric_table_rows": sum(rows(paper).values()), "local_links_checked": len(links), "protected_files_unchanged": len(protected), "references_in_order": citations, "documents": docs, "scope": "Document consistency only; no model/data loading or scientific recomputation; visual QA recorded separately"}
    output = ROOT / "word_integrated_20261126" / "static_checks.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
