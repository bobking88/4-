"""Rasterize only the two paper PDFs for document layout inspection."""

import argparse
import json
from pathlib import Path

import pypdfium2 as pdfium


parser = argparse.ArgumentParser()
parser.add_argument("directory", type=Path)
args = parser.parse_args()
for stem in ("manuscript_en", "supplementary_notes_en"):
    source = args.directory / (stem + ".pdf")
    output = args.directory / stem
    output.mkdir(exist_ok=True)
    pdf = pdfium.PdfDocument(source)
    texts = []
    for index in range(len(pdf)):
        page = pdf[index]
        bitmap = page.render(scale=1.5)
        image = bitmap.to_pil()
        image.save(output / f"page-{index + 1:02}.png")
        text_page = page.get_textpage()
        texts.append({"page": index + 1, "text": text_page.get_text_range()})
        text_page.close()
        bitmap.close()
        page.close()
    pdf.close()
    (output / "page_text.json").write_text(json.dumps(texts, ensure_ascii=False, indent=2), encoding="utf-8")
    print(stem, len(texts))
