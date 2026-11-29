# Cover Letter Working Draft

Status: author review required; not for submission in its present form. Originally prepared against `cc7b54a`; document-placement wording updated for the `word_integrated_20261126` manuscript. Scientific claims and numerical results are unchanged. Author identities, submission history, declarations and authorization remain unconfirmed. Bracketed fields must be resolved by the authors, not inferred from the repository.

---

[SUBMISSION DATE TO BE CONFIRMED]

Dear Editor,

Please consider our manuscript, "Regret-Supervised Cross-Granularity Routing for Visual Role Recognition of Vanadium-Titanium-Related Minerals," as an Article in *Minerals*.

The study addresses a specific question in mineral-image recognition: does selecting more favorable evidence between mineral-species and visual-role classifiers necessarily improve the final class decision? Using 8,529 public specimen images, we investigate a shared network with a direct role expert, a species-to-role expert, a supervised gate and targeted verification. The roles are defined for a visual proxy task, not for predicting grade or prescribing industrial treatment actions.

Our contribution is an explicit, testable link between routing supervision and the quantity it controls. Conditional analysis decomposes routing regret into gate deviation and expert probability separation. It also explains limits on translating a lower routing loss into higher classification accuracy. Matched three-seed comparisons show a routing-regret difference of -0.0177 nat on the fixed split, with a 95% paired cluster-bootstrap interval of -0.0286 to -0.0069 nat. Reductions also occur under photographer holdout and with a second backbone. Stable overall accuracy and macro-F1 gains are not established; this distinction is central to the paper rather than omitted from its interpretation.

The manuscript is intended for readers studying mineral data and visual recognition methods. It complements species classification, multi-label recognition and feature-fusion studies by examining evidence selection and its failure modes. We do not claim a new convolutional backbone, a general convergence theorem or validated industrial sorting performance. The main text presents the network, loss definitions, derivations and short conditional proofs; Appendix A in the same manuscript provides the population-objective counterexample. The supplement retains negative diagnostics and an explicit account of historical reproducibility gaps.

[AUTHOR CONFIRMATION REQUIRED: establish whether this manuscript or overlapping content has been published or is currently under consideration by another journal; insert an accurate declaration only after checking.]

[AUTHOR CONFIRMATION REQUIRED: obtain approval of the final version and its submission to Minerals from every listed author; insert the approval declaration only after that approval exists.]

[AUTHOR CONFIRMATION REQUIRED: disclose any previous submission to an MDPI journal and its identifier, where applicable.]

AI assistance included research discussions, software and documentation preparation, mathematical exposition, and manuscript drafting and translation. It was not limited to language editing. [AUTHOR CONFIRMATION REQUIRED: finalize the tool/version and use-scope disclosure and document human verification before submission.]

Sincerely,

[CORRESPONDING AUTHOR, AFFILIATION AND EMAIL: TO BE DETERMINED]

---

## Internal Preparation Notes

This is a letter draft, not evidence of submission or author consent. Funding, CRediT roles, conflicts, data permissions and the accessible artifact inventory must also be finalized in the manuscript. Do not convert unanswered fields to "none". Proposed or excluded reviewers belong in the submission system, not this letter.

The journal currently allows free-format initial submissions; using an official template is not a prerequisite to this working draft. Its cover-letter requirements and scope were checked on 24 November 2026: [Instructions for Authors](https://www.mdpi.com/journal/minerals/instructions), [Aims and Scope](https://www.mdpi.com/journal/minerals/about). This scope-based rationale is not an editorial assurance of suitability or acceptance.

The manuscript and supplement retain the limitations on test-set exposure, source-domain transfer, three-seed inference and incomplete historical configuration records. This letter neither resolves those limitations nor adds new scientific evidence. The current integration changes manuscript organization and presentation only; the formal technical report, experiment code and protocols remain unchanged.
