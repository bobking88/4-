# Archived result figures

Approved scope: add confusion and mechanism-ablation figures to the submission
manuscript using existing aggregate evidence only. No new inference, resampling,
training, image access, prediction access or model loading.

## Figure 6

- Claim: the final role-confusion patterns remain similar between matched HRGV
  and RSG, with protocol-dependent trade-offs rather than uniform improvement.
- Four panels: fixed HRGV/RSG and photographer-holdout HRGV/RSG.
- Evidence: twelve archived formal confusion matrices, three seeds per method
  and protocol. Normalize each seed by true-class support, then average seeds.
  Do not treat repeated evaluations as independent samples or choose best runs.
- Fixed seeds: 20260727, 20260728, 20260729; holdout seeds: 20260727, 20260729,
  20260730. Holdout pilot 20260728 is excluded.
- Quantitative grid; Python/matplotlib; 170 x 155 mm; common 0-100% color scale;
  display all cells to one decimal place; true roles in rows.
- Report per-class support, three-seed aggregation, final post-verification
  output and absence of cell-level inferential claims in caption.

## Figure 7

- Claim: ablation effects on the supervised routing quantity and final macro F1
  differ; not every component has an established classification benefit.
- Two panels: routing-regret difference in nat and macro-F1 difference in
  percentage points; three matched replacements relative to complete RSG.
- Evidence: three existing paired JSON summaries and their analysis manifest.
  Plot saved differences and percentile 95% intervals without resampling.
- Quantitative grid; Python/matplotlib; 170 x 77 mm; zero reference lines;
  separate units, common row ordering, no significance stars.
- Caption: three formal seeds, 2,000 two-stage paired bootstrap draws, ablation
  minus complete RSG, favorable direction, no multiplicity adjustment.

## Exports and checks

PNG at 600 dpi plus editable-text SVG and PDF. Source-count and effect CSVs,
input SHA-256 identities and all plotted values accompany the figures. Preserve
original matrices and interval files. Verify labels, counts, mean normalization,
direction, units and source agreement; visually inspect figure and Word pages.
No specimen photographs are reproduced. These figures clarify existing evidence
and do not establish a new neural architecture or expand the scientific claims.
