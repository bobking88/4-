# Supplementary Notes: Regret-Supervised Cross-Granularity Routing

> Working supplement, integrated 26 November 2026. Mathematical definitions and proofs are in the main manuscript and its Appendix A. These notes retain supporting diagnostics and historical provenance; no new experiment or numerical recomputation is introduced.

## S1. Negative and Development Evidence

The main paper does not select a successful story by omitting later failures. The following results have different evidential status and are not pooled. NLL entries use nat; classification differences use percentage points.

| Archived diagnostic | Existing observation | Interpretation and limit |
|---|---|---|
| Fixed-expert substitution | Learned-minus-equal-weight NLL differences: fixed split -0.002537, +0.000371, -0.000394; photographer holdout -0.001756, +0.001200, -0.000452; ResNet50 +0.000126, +0.000024, -0.000293 | Nine post-hoc comparisons have inconsistent signs; no stable fixed-expert advantage is established. |
| Gate-only retraining | On one frozen expert checkpoint, regret BCE versus equal weighting reduced validation NLL by 0.001381 and reduced accuracy by 0.1817 points | Three gate initializations share one expert; validation was reused for selection, so they are not three independent expert confirmations. |
| Verifier-aware objective | Final NLL plus regret BCE versus equal weighting reduced validation NLL by 0.000713, but macro F1 was lower by 0.1262 points | Exploratory shared-checkpoint comparison; selecting a theoretically aligned objective did not establish overall generalization benefit. |
| Out-of-sample routing confirmation | Relative to equal weighting: NLL -0.014040 [-0.019431, -0.008724]; target recall -2.476 [-4.381, -0.571] points | Independent expert-seed confirmation improved probability risk but breached the preset one-point recall-harm limit; the candidate was not promoted. |
| TC and ABMP development | TC did not establish a beneficial projection effect; all 27 ABMP development candidates failed their effectiveness gate, with zero target-recall increase capacity for the tested endpoints | Further scalar routing over the same endpoints is not evidence of new classification capacity. |
| LC-RFA and IC-RFA development | No net role-branch classification correction was established; 92/108 existing IC anchor errors were excluded by the old output budget | Branch activity or a small NLL movement does not establish a useful new visual mechanism. |
| MSB-RRE candidate | Implementation and synthetic checks exist, but real mechanism effectiveness remains unvalidated | It is not part of the completed results or a stronger-network claim. No additional candidate experiment is scheduled for the first paper. |

For a fixed checkpoint, $L_{fused}=L_{oracle}+r$. Across separately trained models, $\Delta L_{fused}=\Delta L_{oracle}+\Delta r$. Consequently, cross-model regret improvement does not isolate a gate-only effect; the expert reference can also change.

The out-of-sample confirmation used three independent expert seeds and 10,000 two-stage paired bootstrap resamples, first by expert seed and then by duplicate-image group within species-role strata. It is distinct from the three main routing protocols and their resampling counts. The relevant final evaluation set has already been exposed and is not available as a new untouched confirmation set. Earlier gate-only explorations reused expert-stop or validation data and have weaker status. See the [development archive](../development_diagnostics_appendix.md) for the original comparison directions, splits and nonpromotion decisions.

## S2. Reproducibility Record and Remaining Inputs

### S2.1. Archived Settings

The following settings are transcribed from the existing [configuration review](../reproducibility_materials.md) of 18 formal environment records; no new model or data inspection is performed here.

| Setting | HRGV reference | RSG-HRGV |
|---|---|---|
| Gate hidden / projection output dimensions | 128 / 128 | 128 / 128 |
| Direct / species / KL coefficients | 0.25 / 0.50 / 0.10 | Same |
| Verifier / contrastive coefficients | 0.50 / 0.10 | Same |
| Regret coefficient | 0 | 0.10 |
| Regret target / gap temperatures | 0.20 / 0.50, branch disabled | 0.20 / 0.50 |
| Contrastive temperature | 0.10 | 0.10 |
| Gate input detached | No | Yes |
| Soft target / gap weight | Branch disabled | Both enabled |
| Verification mode | Residual, enabled | Same |
| Both verifier thresholds / strengths | 0.50 / 1 | Same |
| Verifier feature detached | No | No |
| Device / PyTorch record | CUDA / 2.12.1+cu130 | Same |

The source review includes a [snapshot with original-record hashes](../materials_2026-11-03/run_configuration_snapshot.json). This is a configuration excerpt, not a complete archive of every original environment file or a certificate of run completion. Structural dropout values and layer dimensions come from the archived architecture description, not a claim that all were recorded per run.

### S2.2. Unresolved Historical Details

| Item | What is supported | What must not be inferred |
|---|---|---|
| Initialization | Historical notes describe ImageNet-pretrained EfficientNet-B0 and ResNet50 IMAGENET1K_V2 | Per-run weight hashes or identical preprocessing solely from a model name |
| Selection | Notes identify validation macro F1 early stopping and matched strategies | Exact historical epoch limit, patience or minimum improvement for all runs |
| Optimizer and batch | Not recorded in the 18 selected environment records | Optimizer, learning rate, decay or batch size taken from current defaults or later experiments |
| Input transforms | Notes describe matched augmentation | Exact dimensions, crop, normalization or augmentation parameters without historical evidence |
| Hardware and dependencies | CUDA and the recorded PyTorch string | GPU model, memory, driver, cuDNN, Python or a full lockfile; a current hardware probe cannot repair a historical record |
| Source identity | Current documentation and file hashes can be frozen | A modern documentation commit is not the commit used for every old training run |
| Data and weights | Image manifests, provenance and some result artifacts are archived | All images are redistributable, all weights are supplied, or every original URL remains accessible |

### S2.3. Bounded Historical Trace

A follow-up audit completed on 17 November 2026 examined the three main RSG protocol notes, the earlier HRGV note, existing training instructions, metadata-file identities and the available ResNet50 stdout/stderr logs. All 18 selected environment files matched their snapshot hashes. The fixed-split and ResNet50 documentation gives runner commands, but neither records explicit batch size, learning rate, decay or a resolved full argument set. The photographer-holdout note specifies the paired flags and shared training policy, not a complete per-run command. The available ResNet50 stdout includes skips of already completed runs, epoch progress and early-stopping messages; it does not supply the missing optimizer configuration. The stderr file is empty. A stopping epoch is not a record of the configured epoch limit or patience.

The earlier baseline instructions specify an example epoch limit of 30 and batch size of 16, and the baseline summaries name AdamW. Those are historical instructions or family-level descriptions, not evidence that every subsequent RSG run used those exact settings. No value was promoted from a current default or a later experiment into the historical configuration table. The bounded trace therefore strengthens provenance reporting but does not close the missing fields in S2.2. Its inputs and file hashes are listed in the [audit record](archive_trace_2026-11-17.md).

These are substantive reproducibility limitations, not merely missing typography. The one-pass archive trace is complete within its stated scope; repeating the same search or training again cannot repair an old execution record. Exact historical settings may be added only if an identifiable original record is supplied. The supporting information is included here; the public artifact inventory still needs a frozen release identifier. Author identity, funding, conflicts and approval cannot be inferred from the repository and remain author-supplied information. Disclosure of the gaps is not assurance that an editor or reviewer will regard them as acceptable.

## S3. Historical Baseline Provenance

Main Table 2 transcribes existing three-seed aggregate results; it does not recompute scores from predictions. The dataset version is `dataset_final_v1`, with the fixed 5,961/1,284/1,284 split and seeds 20260727, 20260728 and 20260729 according to the archived notes. Row-specific provenance is as follows:

| Main Table 2 rows | Archived source | Method distinction |
|---|---|---|
| Plain ResNet50 and EfficientNet-B0 | [Formal baseline summary](../../../outputs/training/formal_experiment_summary_v1.md) | ImageNet initialization, weighted cross-entropy; historical summary names AdamW and early stopping. |
| Weighted Focal Loss | [Three-seed Focal note](../../experiment_records/2026-07-30_focal_loss_three_seed_ablation.md) | The note describes replacing weighted cross-entropy with weighted Focal Loss, gamma 2, under matched within-study settings. |
| Role-aware precursor | [Role-aware experiment note](../../experiment_records/2026-07-30_role_aware_hard_negative_learning.md) | Four-role head, auxiliary binary head and 128-dimensional projection; loss weights 1, 0.25 and 0.10. |
| Hierarchical precursor | [Hierarchical aggregate table](../../../outputs/business_metrics/hierarchical_efficientnet_b0/hierarchical_metrics_three_seed.md) and the preceding role-aware note | Adds the 17-species head and species-to-role aggregation. Its consistency direction is role-to-mapped KL, unlike the mapped-to-direct KL in R9b; it is not merely HRGV without a gate. |
| Coupled residual HRGV and RSG-HRGV | [RSG fixed-split note](../../experiment_records/2026-08-22_rsg_hrgv.md) and main Table 3 | Shared inference topology; training differs in regret supervision and gate-input detachment. |

Focal Loss [19] and AdamW [20] are established components; reference numbers follow the main manuscript and do not establish the precise historical arguments of our local implementations. This table is limited to already completed baselines. It neither reproduces the cited external papers on a common dataset nor constitutes a comparison with current state-of-the-art architectures. The earlier [HRGV record](../../experiment_records/2026-08-22_hrgv_network.md) states that plain-CNN per-image predictions were not saved; only their seed summaries are used here. No paired interval is reconstructed from those summaries.

There is an unresolved reporting discrepancy outside the two selected main Table 2 metrics: for the same plain EfficientNet-B0 target-recall mean of 71.98%, the old class-recall table reports a sample standard deviation of 0.83 percentage points, whereas the binary proxy table reports 0.46. If both summarize the same target labels, predictions and seeds, the recall statistic should coincide. The archived tables alone do not establish the cause. Main Table 2 therefore does not copy target-recall dispersion from either version; this is an explicitly disclosed exclusion, not a correction of the historical record. The discrepancy does not concern the separate HRGV/RSG rows in main Table 3. Raw predictions and new calculations were not used to resolve it in this non-experimental consolidation.

## Supplementary References

19. Lin, T.-Y.; Goyal, P.; Girshick, R.; He, K.; Dollár, P. Focal Loss for Dense Object Detection. In *Proceedings of the IEEE International Conference on Computer Vision (ICCV)*; **2017**; pp. 2980-2988. [Conference record](https://openaccess.thecvf.com/content_iccv_2017/html/Lin_Focal_Loss_for_ICCV_2017_paper.html).

20. Loshchilov, I.; Hutter, F. Decoupled Weight Decay Regularization. In *Proceedings of the International Conference on Learning Representations (ICLR)*; **2019**. [Conference record](https://openreview.net/forum?id=Bkg6RiCqY7); [author version and publication note](https://arxiv.org/abs/1711.05101).
