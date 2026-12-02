# Final layout verification

Date: 2026-12-02. Exporter: existing hidden Microsoft Word read-only PDF driver;
no source DOCX save. Renderer: bundled pypdfium2 at 1.5 scale.

- Main manuscript: 19 pages, eight figures, six tables and 31 editable display
  equations. Figure 6 is on page 13; Figure 7 is on page 15; former Figure 6
  is Figure 8 on page 16. Figure captions remain with their graphics.
- Supplement: four pages, four tables, unchanged source text.
- All 19+4 first-pass page images were viewed. Final images were compared by
  SHA-256: main pages 5, 12 and 15 changed and were viewed again; other 16 main
  pages and all four supplement pages were byte-identical to inspected pages.
- Corrections: distinguish actual figure captions from body paragraphs starting
  with a figure reference; link soft targets to T2/T4-T5 and isolation to T3.
- No visible clipping, overlapping labels, split captions or missing formulas.
  The long dataset table continues with a repeated header. Author placeholders
  and acknowledged reproducibility gaps intentionally remain.

The first final-export attempt was rejected by an approval-service quota error
and did not execute. After task continuation, the original approval channel
authorized the read-only export. No alternate bypass was used.

Final file identities:

| File | SHA-256 |
|---|---|
| manuscript_en.pdf | 784645696a76dedad2eef229abf08650713191350b4dbf818a066c3fb6e96b24 |
| supplementary_notes_en.pdf | 14ca588b2297c9a7172bca351040043ac6eb61fe413e270ab7c1bc5959ecc9eb |

Word/source identities and aggregate consistency checks are in the sibling
`build_evidence.json` and `static_checks.json`. These are document QA results,
not new model experiments or independent confirmation of scientific novelty.
