"""Format the archived manuscript; never import project or experiment modules."""

import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

from docx import Document
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor


ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[2]
SOURCE_REF = "codex/theory-aware-report"
FILES = ("manuscript_en", "supplementary_notes_en")


def pandoc(executable, arguments, text=None):
    run = subprocess.run(
        [executable, *arguments], input=text, text=True, encoding="utf-8",
        capture_output=True, check=True,
    )
    if run.stderr.strip():
        raise RuntimeError(run.stderr)
    return run.stdout


def transform(ast, source_ref):
    title = ast["blocks"].pop(0)
    assert title["t"] == "Header"
    ast["meta"]["title"] = {"t": "MetaInlines", "c": title["c"][2]}
    assert ast["blocks"][0]["t"] == "BlockQuote"
    ast["blocks"].pop(0)
    tags = []

    def walk(value):
        if isinstance(value, list):
            return [walk(item) for item in value]
        if not isinstance(value, dict):
            return value
        kind = value.get("t")
        if kind == "Header":
            value["c"][0] -= 1
        elif kind == "Math":
            latex = value["c"][1]
            tag = re.search(r"\\tag\{([^}]+)\}", latex)
            if tag:
                tags.append(tag[1])
                latex = latex[:tag.start()] + latex[tag.end():]
                latex += r"\qquad\text{(" + tag[1] + ")}"
            value["c"][1] = latex
        elif kind in {"Image", "Link"}:
            destination = value["c"][-1][0]
            if not re.match(r"(?:https?://|#)", destination):
                path = (ROOT / destination).resolve()
                path.relative_to(REPO)
                if kind == "Image":
                    assert path.suffix == ".png" and path.is_file()
                    value["c"][-1][0] = path.as_posix()
                    value["c"][0][2] += [["width", "16.9cm"]]
                else:
                    value["c"][-1][0] = (
                        "https://github.com/bobking88/4-/blob/" + source_ref
                        + "/" + path.relative_to(REPO).as_posix()
                    )
        elif kind == "Str":
            value["c"] = value["c"].replace("+/-", "\u00b1")
        return {key: walk(item) for key, item in value.items()}

    ast = walk(ast)
    return ast, tags


def style_document(path):
    document = Document(path)
    section = document.sections[0]
    section.page_width, section.page_height = Cm(21), Cm(29.7)
    section.left_margin = section.right_margin = Cm(1.9)
    section.top_margin = section.bottom_margin = Cm(1.8)
    styles = {style.name: style for style in document.styles}
    for name in ("Normal", "Body Text", "First Paragraph", "Caption", "Table", "Compact"):
        if name in styles:
            style = styles[name]
            style.font.name = "Times New Roman"
            style.font.size = Pt(10.5)
            style.font.color.rgb = RGBColor(0, 0, 0)
            style.paragraph_format.line_spacing = 1.10
            style.paragraph_format.space_after = Pt(6)
    for name, size in (("Title", 17), ("Heading 1", 13), ("Heading 2", 11.5), ("Heading 3", 10.5)):
        style = styles[name]
        style.font.name = "Times New Roman"
        style.font.size = Pt(size)
        style.font.color.rgb = RGBColor(0, 0, 0)
        style.font.bold = True
        style.paragraph_format.space_before = Pt(10)
        style.paragraph_format.space_after = Pt(6)
        style.paragraph_format.keep_with_next = True
    for paragraph in document.paragraphs:
        paragraph.paragraph_format.widow_control = True
        if paragraph.text.startswith("Table "):
            paragraph.paragraph_format.keep_with_next = True
        if paragraph._p.xpath(".//w:drawing"):
            paragraph.paragraph_format.keep_with_next = True
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        if paragraph._p.xpath("./m:oMathPara"):
            paragraph.paragraph_format.keep_together = True
            paragraph.paragraph_format.space_before = Pt(5)
            paragraph.paragraph_format.space_after = Pt(7)
        if re.match(r"^Figure \d+\.\s", paragraph.text):
            paragraph.paragraph_format.keep_together = True
            for run in paragraph.runs:
                run.font.size = Pt(9)
    paragraphs = document.paragraphs
    for current, following in zip(paragraphs, paragraphs[1:]):
        if following._p.xpath("./m:oMathPara") and current.text.strip():
            current.paragraph_format.keep_with_next = True
    for shape in document.inline_shapes:
        if shape.height > Cm(17):
            ratio = Cm(17) / shape.height
            shape.width = int(shape.width * ratio)
            shape.height = Cm(17)
    for table in document.tables:
        count = len(table.columns)
        if count == 0:
            count = len(table._tbl.tr_lst[0].tc_lst)
            assert all(len(row.tc_lst) == count for row in table._tbl.tr_lst)
            for _ in range(count):
                table._tbl.tblGrid.append(OxmlElement("w:gridCol"))
        table.autofit = False
        keep_short_result_table = table.rows[0].cells[0].text in {"Model or training strategy", "Configuration"}
        widths = ([2.5] + [14.7 / (count - 1)] * (count - 1)) if count >= 7 else [17.2 / count] * count
        if [cell.text for cell in table.rows[0].cells] == ["Role", "Mineral label", "Train", "Validation", "Test", "Total"]:
            widths = [1.2, 4.0, 3.0, 3.0, 3.0, 3.0]
        props = table._tbl.tblPr
        borders = OxmlElement("w:tblBorders")
        for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
            node = OxmlElement("w:" + edge)
            for name, value in (("val", "single"), ("sz", "4"), ("color", "D9D9D9")):
                node.set(qn("w:" + name), value)
            borders.append(node)
        props.append(borders)
        for column, width in zip(table.columns, widths):
            column.width = Cm(width)
        for row_index, row in enumerate(table.rows):
            if row_index == 0:
                row._tr.get_or_add_trPr().append(OxmlElement("w:tblHeader"))
            row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
            for cell_index, cell in enumerate(row.cells):
                cell.width = Cm(widths[cell_index])
                cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
                margin = OxmlElement("w:tcMar")
                for edge in ("top", "left", "bottom", "right"):
                    node = OxmlElement("w:" + edge)
                    node.set(qn("w:w"), "70")
                    node.set(qn("w:type"), "dxa")
                    margin.append(node)
                cell._tc.get_or_add_tcPr().append(margin)
                if row_index == 0:
                    shade = OxmlElement("w:shd")
                    shade.set(qn("w:fill"), "E8EDF1")
                    cell._tc.get_or_add_tcPr().append(shade)
                for paragraph in cell.paragraphs:
                    narrative = len(re.findall(r"[A-Za-z]", paragraph.text)) > 25
                    paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT if cell_index == 0 or narrative else WD_ALIGN_PARAGRAPH.CENTER
                    paragraph.paragraph_format.space_after = Pt(3)
                    paragraph.paragraph_format.line_spacing = 1.0
                    if row_index == 0 or (keep_short_result_table and row_index < len(table.rows) - 1):
                        paragraph.paragraph_format.keep_with_next = True
                    for run in paragraph.runs:
                        run.font.size = Pt(9 if count >= 7 else 9.5)
                        if row_index == 0:
                            run.font.bold = True
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    field = OxmlElement("w:fldSimple")
    field.set(qn("w:instr"), "PAGE")
    footer._p.append(field)
    document.core_properties.author = ""
    document.core_properties.last_modified_by = ""
    document.save(path)
    return {
        "tables": len(document.tables), "figures": len(document.inline_shapes),
        "editable_math_objects": len(document._element.xpath(".//m:oMath")),
        "display_math_paragraphs": len(document._element.xpath(".//m:oMathPara")),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--pandoc", required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--source-ref", default=SOURCE_REF)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    evidence = {"provenance_link_ref": args.source_ref, "source_identity": "Per-document SHA-256 below; link ref alone does not identify uncommitted sources", "documents": {}}
    for name in FILES:
        source = ROOT / (name + ".md")
        ast = json.loads(pandoc(args.pandoc, ["-f", "markdown-implicit_figures", "-t", "json", str(source)]))
        ast, tags = transform(ast, args.source_ref)
        target = args.output_dir / (name + ".docx")
        pandoc(args.pandoc, ["-f", "json", "-t", "docx", "-s", "-o", str(target)], json.dumps(ast))
        details = style_document(target)
        assert details["display_math_paragraphs"] == len(tags)
        details.update({"equation_tags": tags, "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(), "docx_sha256": hashlib.sha256(target.read_bytes()).hexdigest()})
        evidence["documents"][name] = details
    (args.output_dir / "build_evidence.json").write_text(json.dumps(evidence, indent=2), encoding="utf-8")
    print(json.dumps(evidence, indent=2))


if __name__ == "__main__":
    main()
