# Regret-Supervised Cross-Granularity Routing for Visual Role Recognition of Vanadium-Titanium-Related Minerals

> English submission working draft, integrated 26 November 2026; results presentation revised 2 December and reference context revised 3 December 2026. The verifier analysis and interpretation of gradient coupling were revised on 5 December. Provisional target: Minerals, Article. Key derivations and short proofs are in the main text; Appendix A is part of this same manuscript. Author metadata, historical implementation gaps and final author approval remain open in [README](README.md). No new experiment is introduced and the official technical report is unchanged. The proposed specimen plate is deferred pending image-publication permission.

**Authors:** [AUTHOR INPUT REQUIRED: names, order, affiliations, corresponding author and email]

## Abstract

Public mineral photographs contain heterogeneous backgrounds and visually similar minerals, making the reliability of classification evidence difficult to assess. We study cross-granularity routing for four visual proxy roles using 8,529 images with seventeen mineral-label categories. A Regret-Supervised Hierarchical Risk-Gated Verification Network (RSG-HRGV-Net) combines a direct role expert with a species-to-role expert. Training-time expert loss differences supply soft routing targets, while two verifiers regulate target acceptance. Conditional analysis relates routing regret to gate deviation and expert probability separation and distinguishes routing improvement from classification improvement. Against a matched reference, three-seed experiments reduced mean routing regret by 0.0177 nat (95% paired cluster-bootstrap interval: -0.0286 to -0.0069). The reduction persisted under photographer holdout (-0.0353 nat) and a ResNet50 backbone (-0.0333 nat). Fixed-split accuracy was 76.45% and macro F1 was 74.76%, but their paired differences did not establish stable overall classification gains. Component analyses exposed trade-offs between interference rejection and target recall. These results support a bounded routing mechanism for public specimen images, rather than a new convolutional backbone or validated industrial sorting performance.

**Keywords:** mineral image recognition; vanadium-titanium-related minerals; hierarchical classification; mixture of experts; regret supervision; hard negatives

## 1. Introduction

Visual mineral recognition can assist the organization and interpretation of specimen photographs, but its output should not be confused with chemical composition or recoverable value. In vanadium-titanium-related mineral collections, dark target minerals can resemble titanium-bearing or metallic-luster interference minerals. A model may also respond to associated minerals, matrix material, or photographic background. We therefore consider a closed-set visual proxy task rather than ore-grade estimation or operational sorting.

Public mineral-image studies already address several of these challenges. Wu et al. studied multi-label mineral identification from images containing associated minerals [1]. Ji et al. combined image features with out-of-distribution detection to distinguish known and unknown minerals [2]. MineralImage5k addressed raw-specimen recognition and description [3], whereas Zhang et al. investigated multi-view evolutionary feature fusion for iron-ore images [4]. Their tasks differ in labels, acquisition conditions and evaluation protocols; published accuracies are not directly comparable with the present four-role task.

Other mineral-recognition studies use complementary physical attributes or finer visual representations. Zeng et al. combined images with Mohs hardness [5], while Wan et al. used progressive training over image-puzzle granularities with Next-ViT [6]. Our two granularities instead refer to label semantics: mineral-label probabilities are aggregated into the role space of a direct role predictor. This is neither multimodal acquisition nor multiscale image processing. Hierarchy-aware classification already uses class relationships to shape predictions and error severity, as illustrated by Bertinetto et al. [7]. Our role mapping organizes a specific proxy task; it is not a new general principle of hierarchical classification.

Our question concerns evidence selection within one network. A classifier trained directly on coarse visual roles and a classifier trained on mineral species can induce different role probabilities for the same image. Which evidence should receive more weight, and does better evidence selection necessarily improve the final class prediction? Expert gating is not itself new: it is central to mixtures of experts [8]. Li et al. aggregate program representations at multiple granularities for high-level synthesis [9], whereas THOR-MoE uses task-guided and context-responsive routing for translation [10]. Dann et al. analyze routing under unknown mixtures of source domains [11]. Learning to defer also studies supervised expert selection: Mozannar and Sontag derive a consistent surrogate for a classifier that can defer to a downstream expert [12]. That discrete system decision differs from our continuous fusion of two internal probability distributions. These settings and their guarantees do not transfer automatically to the label-conditioned, two-expert probability regret measured here. The contribution is the task-specific supervision and diagnosis of two semantic granularities, not the invention of experts, gates, or regret.

We investigate a Regret-Supervised Hierarchical Risk-Gated Verification Network (RSG-HRGV-Net). A shared convolutional representation supports a direct four-role expert and a seventeen-label mineral expert mapped into the same four-role space. The gate receives training-only soft targets derived from the experts' true-class losses. Two local verifiers and a neutral-zone posterior correction address target confusion with titanium-bearing and metallic-luster interference. We analyze the routing objective separately from the final classification objective.

The study makes three bounded contributions. First, it organizes cross-granularity evidence and targeted verification in a shared network with explicit routing supervision. Second, it derives conditional relationships between routing regret, gate deviation and expert separation, together with limits on their classification implications. Third, it tests these mechanisms using matched three-seed comparisons, photographer holdout, a second convolutional backbone and component ablations. The main empirical finding is lower predefined routing regret; stable overall classification superiority and stronger network expressivity are not established.

## 2. Materials and Methods

### 2.1. Images, Labels and Evaluation Protocols

The study uses a project-curated collection of 8,529 public mineral-specimen images from the Mindat ecosystem, frozen as dataset_final_v1. It is not an independently established public benchmark. Table 1 lists all seventeen mineral-label categories, their four visual-role assignments and the fixed split counts. We retain the name "species expert" for the model branch, but its labels are operational dataset categories rather than a uniformly species-resolved mineralogical taxonomy; in particular, feldspar and pyroxene are broader labels.

The four roles distinguish target proxies (T; 1,661 images), titanium-bearing interference (Ti; 3,268), gangue/waste-rock proxies (G; 2,427), and metallic-luster interference (Met; 1,173). The two interference groups separate confusions involving titanium-bearing minerals and metallic appearance instead of merging all non-targets into one class. The gangue group supplies additional non-target appearance variation. These are fixed visual-task assignments, not universal economic values or process-stage decisions; minerals called interference or gangue here may have value in another context. Each mineral label maps to exactly one role, specifying the nonzero entries of the aggregation matrix in R3. Role membership is a study annotation, not a chemical measurement inferred from pixels.

**Table 1.** Frozen mineral-label-to-role mapping and image counts, before training augmentation. T: target proxy; Ti: titanium-bearing interference; G: gangue/waste-rock proxy; Met: metallic-luster interference. Counts refer to images, not confirmed distinct physical specimens. The matrix columns follow the implementation's sorted label order; this table groups labels by role for readability.

| Role | Mineral label | Train | Validation | Test | Total |
|---|---|---:|---:|---:|---:|
| T | ilmenite | 223 | 49 | 50 | 322 |
| T | magnetite | 922 | 197 | 197 | 1316 |
| T | titanomagnetite | 15 | 4 | 4 | 23 |
| Ti | anatase | 833 | 179 | 179 | 1191 |
| Ti | perovskite | 262 | 55 | 56 | 373 |
| Ti | rutile | 951 | 204 | 204 | 1359 |
| Ti | titanite | 241 | 52 | 52 | 345 |
| G | calcite | 237 | 51 | 51 | 339 |
| G | feldspar | 210 | 46 | 46 | 302 |
| G | fluorapatite | 374 | 81 | 80 | 535 |
| G | pyroxene | 343 | 74 | 74 | 491 |
| G | quartz | 180 | 40 | 40 | 260 |
| G | vesuvianite | 350 | 75 | 75 | 500 |
| Met | chalcopyrite | 212 | 45 | 46 | 303 |
| Met | goethite | 188 | 41 | 41 | 270 |
| Met | hematite | 211 | 46 | 45 | 302 |
| Met | pyrite | 209 | 45 | 44 | 298 |
| All | 17 labels | 5961 | 1284 | 1284 | 8529 |

The target role includes ilmenite, titanomagnetite and ordinary magnetite proxy samples. The initial catalogue contained 35 titanomagnetite-labelled images; 23 remain in the frozen dataset after duplicate/conflict screening, with only four in its test split. Ordinary magnetite contributes 1,316 target images and is not treated as confirmed titanomagnetite. Consequently, pooled target-role performance cannot establish reliable titanomagnetite-specific recognition or vanadium/titanium content prediction. The counts also expose substantial imbalance at both role and mineral-label levels; inverse-frequency training weights are defined in Section 2.4.1.

Source-page links, photo identifiers, mineral labels and screening decisions are retained in the image catalogue. SHA-256, Mindat photo identifiers and perceptual hashes identify exact or near-duplicate groups; the fixed split contains 5,961 training, 1,284 validation and 1,284 test images, with recorded duplicate groups and photo identifiers confined to one split. This does not prove independence of all physical specimens, since different views may escape grouping. Augmentation is applied only during training and is not counted as additional source images. Screening addresses unclear subjects, excessive mineral mixtures, severe blur or exposure problems, and unsuitable imaging modes. The finalization record removes 32 excluded images and quarantines two expert-review cases from an 8,563-image pre-finalization split. Residual ambiguity remains because a page label need not identify the only visible mineral. The audit trail does not establish that every image received expert mineralogical confirmation.

A separate photographer-holdout protocol uses 5,639 images with photographer metadata and splits them into 3,947/846/846 training/validation/test images. The 2,890 images without that field are excluded from this protocol. Photographer identities and duplicate-group identifiers do not overlap between splits. Dependence-aware validation motivates separating correlated groups, although the appropriate grouping depends on the intended prediction setting [13]. Our protocol is a fixed grouped holdout, not repeated blocked cross-validation. It tests transfer across photographic sources within the same image ecosystem, not across websites, mines or industrial installations.

Fixed-split and second-backbone comparisons use seeds 20260727, 20260728 and 20260729. Photographer-holdout confirmation uses 20260727, 20260729 and 20260730; its development seed 20260728 is excluded from that formal estimate. The fixed test set also informed historical error analysis, so its results are not presented as a previously untouched prospective confirmation. Development diagnostics and their exposure status remain separately archived.

### 2.2. Cross-Granularity Experts and Gate

Figures 1 and 2 separate the inference network from its training-only supervision. EfficientNet-B0 [14] provides pooled features; a matched ResNet50 [15] experiment tests portability of the routing mechanism. For the EfficientNet-B0 configuration,

$$
h=f_\theta(x)\in\mathbb{R}^{1280},\qquad \widetilde h=\operatorname{Dropout}(h).
\tag{R1}
$$

Two affine heads with biases produce direct role and species probabilities:

$$
p_d(\cdot\mid x)=\operatorname{softmax}(W_d\widetilde h+b_d),\qquad
p_s(\cdot\mid x)=\operatorname{softmax}(W_s\widetilde h+b_s).
\tag{R2}
$$

The fixed mapping $A\in\{0,1\}^{4\times17}$ has one nonzero entry per column and induces

$$
p_m(\cdot\mid x)=A p_s(\cdot\mid x).
\tag{R3}
$$

Let $\bar H(p)=-\sum_jp_j\log p_j/\log4$ be normalized entropy and let $D_{\mathrm{JS}}$ denote Jensen-Shannon divergence with midpoint $(p_d+p_m)/2$. The gate receives pooled features and three reliability descriptors:

$$
z=\left[h,\bar H(p_d),\bar H(p_m),D_{\mathrm{JS}}(p_d\Vert p_m)\right],\qquad
g(x)=\sigma\!\left(G_\phi(\operatorname{sg}(z))\right).
\tag{R4}
$$

Here $\operatorname{sg}$ is stop-gradient. The gate has dimensions $1283\to128\to1$, with ReLU, dropout of 0.10 and sigmoid. Its output weights the direct expert:

$$
p_f(y\mid x)=g(x)p_d(y\mid x)+[1-g(x)]p_m(y\mid x).
\tag{R5}
$$

Stopping gradients changes training dependencies, not forward values. Relative to the matched HRGV reference, RSG preserves the inference topology and changes supervision and gate-input gradient flow. It is not a new convolutional operator or an established enlargement of the inference function class.

![Figure 1. RSG inference network.](figures_20261126/rsg_inference.png)

**Figure 1.** RSG-HRGV-Net inference network for the EfficientNet-B0 configuration. One pooled representation supports a direct role expert, a species expert with fixed role aggregation, and two target verifiers. The gate combines the two role distributions before neutral-zone verification. Repeated tensor names reuse the same outputs, not additional inputs or duplicated networks. R1-R8 identify the corresponding equations. Stop-gradient is shown at its training boundary but does not change forward values. Verifier features remain coupled to the backbone. No true label enters inference.

### 2.3. Targeted Verification

Two binary affine heads, each $1280\to2$, estimate target probabilities $v_{Ti}$ and $v_{Met}$ on the target-versus-titanium and target-versus-metallic role subsets. For a verifier indexed by $h$, define

$$
c_h(v_h)=\frac{[\tau_h-v_h]_+}{\tau_h},\qquad
\eta(x)=\beta_{Ti}c_{Ti}(v_{Ti})+\beta_{Met}c_{Met}(v_{Met}),\qquad
\tau_h\in(0,1],\ \beta_h\ge0.
\tag{R6}
$$

With $T$ denoting the target role, the final posterior is

$$
q_T=\frac{p_{f,T}e^{-\eta}}{p_{f,T}e^{-\eta}+\sum_{j\ne T}p_{f,j}},
\tag{R7}
$$

$$
q_j=\frac{p_{f,j}}{p_{f,T}e^{-\eta}+\sum_{\ell\ne T}p_{f,\ell}},\qquad j\ne T.
\tag{R8}
$$

If both verifiers reach their neutral thresholds, $\eta=0$ and $q=p_f$. For a non-target role $j$ with positive probability, cancellation of the common normalizer in R7-R8 gives

$$
\frac{q_T}{q_j}=\frac{p_{f,T}}{p_{f,j}}e^{-\eta},\qquad
\frac{\partial}{\partial c_h}\log\frac{q_T}{q_j}=-\beta_h\le0.
\tag{R8a}
$$

The derivative holds with the fused probabilities and other penalties fixed. Non-target odds $q_j/q_k=p_{f,j}/p_{f,k}$ are preserved. Thus, verification has a known direction but not a guaranteed benefit: an erroneous verifier can suppress a genuine target. This property motivates reporting interference-to-target rates together with target recall.

Does the expert that assigns more probability to the true role before verification still do so afterwards? Fix the two expert outputs and the verifier penalty for one image. Write $s_T=\exp(-\eta)$, $s_j=1$ for $j\ne T$, and $Z_e=1-(1-s_T)p_{e,T}$ for expert $e\in\{d,m\}$. Substituting R5 into R7-R8 and differentiating the ratio gives

$$
\frac{d q_y}{dg}=
\frac{s_y(p_{d,y}Z_m-p_{m,y}Z_d)}
     {[(1-g)Z_m+gZ_d]^2}.
\tag{R8b}
$$

The denominator is positive. For a true target, the cross-product in parentheses reduces to $p_{d,T}-p_{m,T}$: verification preserves the ordering of experts by target probability. For a non-target role, the ordering can reverse. For example, let the experts assign probabilities $(0.20,0.32)$ and $(0.60,0.30)$ to the target and the true non-target role, respectively, with the remaining mass on the other roles. Before verification the direct expert is preferable (0.32 versus 0.30); with $s_T=1/2$, its verified probability is lower ($0.32/0.90<0.30/0.70$). Greater direct-expert weight then lowers routing regret but raises verified true-role log loss. This is a consequence of the network equations, not an estimate of reversal frequency in the dataset.

### 2.4. Joint Objective and Regret Supervision

The joint objective is

$$
\mathcal L=\mathcal L_{role}
+\lambda_d\mathcal L_{direct}
+\lambda_s\mathcal L_{species}
+\lambda_c\mathcal L_{KL}
+\lambda_v(\mathcal L_{Ti}+\mathcal L_{Met})
+\lambda_{con}\mathcal L_{contrast}
+\lambda_g\mathcal L_{reg}.
\tag{R9}
$$

Figure 2 connects the joint objective to the network. The first three terms supervise the final posterior and the two expert heads. A normalized projection $1280\to1280\to128$ supplies role-aware contrast; it is used during training only. The following definitions specify the weighting, subset masks and normalization needed to distinguish the implemented objective from related losses.

![Figure 2. RSG training supervision.](figures_20261126/rsg_training.png)

**Figure 2.** Training-only supervision corresponding to R9-R12. Expert true-role losses generate a soft target and a bounded gap weight. Both are detached, and the complete gate input is detached as shown in Figure 1. Dashed arrows denote supervision; the reused gate output is produced by the inference network. The contrast projection and auxiliary heads participate in the joint objective, while only the regret branch is locally isolated from expert parameters. R12 is abbreviated in the figure; its clipping, batch normalization and zero-weight branch are defined in the text.

#### 2.4.1. Classification and Consistency

Let $\mathcal B$ denote a batch, with role label $y_i$ and species label $s_i$. For positive training-class counts $n_c$, the mean-normalized inverse-frequency weight is $\omega_c=(1/n_c)/(K^{-1}\sum_{k=1}^{K}1/n_k)$. Role and species weights use their respective training counts. In real-probability notation,

$$
\begin{aligned}
\mathcal C_\omega(p,y;\mathcal B)
&=-\frac{\sum_{i\in\mathcal B}\omega_{y_i}\log p_{i,y_i}}
{\sum_{i\in\mathcal B}\omega_{y_i}},\\
\mathcal L_{role}&=\mathcal C_{\omega^r}(q,y;\mathcal B),\qquad
\mathcal L_{direct}=\mathcal C_{\omega^r}(p_d,y;\mathcal B),\\
\mathcal L_{species}&=\mathcal C_{\omega^s}(p_s,s;\mathcal B).
\end{aligned}
\tag{R9a}
$$

The denominator is the sum of the observed label weights, not the number of images. The consistency term uses a batch mean and the mapped-to-direct KL direction:

$$
\mathcal L_{KL}=\frac1{|\mathcal B|}\sum_{i\in\mathcal B}
\sum_{c=1}^{4}p_{m,ic}\log\frac{p_{m,ic}}{p_{d,ic}}.
\tag{R9b}
$$

#### 2.4.2. Masked Verification

For $h\in\{Ti,Met\}$, define $\mathcal B_h=\{i\in\mathcal B:y_i\in\{T,h\}\}$ and $b_i=\mathbf1[y_i=T]$. Given verifier target probability $v_{h,i}$,

$$
\mathcal L_h=-\frac1{|\mathcal B_h|}\sum_{i\in\mathcal B_h}
\left[b_i\log v_{h,i}+(1-b_i)\log(1-v_{h,i})\right].
\tag{R9c}
$$

Each verifier uses unweighted binary cross-entropy. An empty subset returns a zero connected to the computation graph. The two subset means are added; the subsets are not pooled into one mean. The index $h$ here identifies a verifier, not the feature vector in R1.

#### 2.4.3. Role-Aware Contrast

Let $e_i$ be a normalized projected feature and $\kappa_{ij}=e_i^\top e_j/T_{con}$. All indices below refer to the current batch:

$$
\begin{gathered}
P_i=\{j\in\mathcal B\setminus\{i\}:y_j=y_i\},\qquad
I=\{i\in\mathcal B:P_i\ne\varnothing,\ N_i\ne\varnothing\},\\
N_i=\begin{cases}
\{j:y_j\in\{Ti,Met\}\},&y_i=T,\\
\{j:y_j=T\},&y_i\in\{Ti,Met\},\\
\varnothing,&\text{other roles},
\end{cases}
\end{gathered}
\tag{R9d}
$$

$$
\mathcal L_{contrast}=-\frac1{|I|}\sum_{i\in I}
\log\frac{\sum_{j\in P_i}\exp(\kappa_{ij})}
{\sum_{j\in P_i\cup N_i}\exp(\kappa_{ij})}.
\tag{R9e}
$$

The loss is zero when $I$ is empty or the batch has fewer than two images. Positive exponential scores are summed before the logarithm; replacing this with an average of individual positive-pair log losses changes the objective. Khosla et al. analyze both inside-log and outside-log positive aggregation in supervised contrastive learning [16]. For identical fixed positive and denominator sets, their inside-log positive averaging adds only the parameter-independent term $\log|P_i|$ to our per-anchor loss. Our role mask changes the participating relationships: gangue is neither an anchor nor a negative, and titanium and metallic interference are not direct negatives for one another. Main classification and other losses still supervise those relationships. This component is a role-masked adaptation, not a new contrastive principle or the standard SupCon objective. Its removal ablation does not establish superiority over SupCon.

Numerical clipping and graph-zero conventions remain implementation details of the archived source. Historical per-run source identities are incomplete (Supplementary Note S2); the equations do not retrospectively certify every training binary.

#### 2.4.4. Regret Supervision

For the true role $y$, define training-time expert losses and their difference:

$$
\ell_d=-\log p_d(y\mid x),\qquad
\ell_m=-\log p_m(y\mid x),\qquad
\Delta=\ell_m-\ell_d.
\tag{R10}
$$

The soft gate target and bounded gap weight are

$$
g^*=\sigma(\Delta/T_r),\qquad
w=\tanh(|\Delta|/T_w),\qquad T_r,T_w>0.
\tag{R11}
$$

Let $W_{\mathcal B}=\sum_{i\in\mathcal B}\operatorname{sg}(w_i)$ and $\widetilde g_i=\operatorname{clip}(g_i,\varepsilon_{\mathrm{num}},1-\varepsilon_{\mathrm{num}})$. The implemented batch loss is

$$
\mathcal L_{reg}^{\mathcal B}=
\begin{cases}
\dfrac{\sum_{i\in\mathcal B}\operatorname{sg}(w_i)
\operatorname{BCE}(\widetilde g_i,\operatorname{sg}(g_i^*))}{W_{\mathcal B}},
& W_{\mathcal B}>\varepsilon_{\mathrm{num}},\\
0,&W_{\mathcal B}\le\varepsilon_{\mathrm{num}}.
\end{cases}
\tag{R12}
$$

The numerical floor depends on the implementation dtype. The target approaches one when the direct expert assigns the true role greater probability, and zero when the mapped expert does. Gap weighting reduces supervision for nearly equivalent experts. Both targets and weights are detached, as is the complete gate input. Other task losses continue to train the shared representation. A batch-normalized expectation must not be silently replaced by a population ratio of expectations.

### 2.5. Conditional Routing Analysis

#### 2.5.1. Exact Routing Regret and Gradient Isolation

For one labelled sample, let $a=p_d(y\mid x)$, $b=p_m(y\mid x)$, $a,b\ge\varepsilon>0$, $g_o=\mathbf1[a\ge b]$, $M=\max(a,b)$, $d=|a-b|$ and $\delta=|g-g_o|$. The probability oracle $g_o$ uses the true label and is diagnostic, not deployable. For $p_g=ga+(1-g)b$,

$$
p_g=M-\delta d,\qquad
r=-\log p_g+\log M=-\log(1-\delta d/M),\qquad
0\le r\le\delta d/\varepsilon.
\tag{T1}
$$

**Derivation.** When $a\ge b$, $p_g=a-(1-g)(a-b)=M-\delta d$; when $a<b$, $p_g=b-g(b-a)$ gives the same expression. Applying $|(-\log t)'|\le1/\varepsilon$ on $[\varepsilon,1]$ proves the bound. The sample-specific choice $\varepsilon_i=\min(a_i,b_i)$ gives the local diagnostic bound $B_i^{loc}=\delta_i d_i/\min(a_i,b_i)$ used in Section 3.5. For fixed $M$ and feasible $\delta d<M$, the partial derivatives of regret with respect to $\delta$ and $d$ are $d/(M-\delta d)$ and $\delta/(M-\delta d)$. They are nonnegative and strictly positive only when the other factor is positive. This links routing regret to gate deviation and normalized expert separation; it does not order samples with different $M$ or uniquely derive the tanh weight in R11.

For $\Delta\ne0$, the sigmoid target satisfies

$$
|g^*-g_o|=\frac{1}{1+e^{|\Delta|/T_r}}
\le e^{-|\Delta|/T_r}.
\tag{T2}
$$

It approaches hard expert selection when evidence is well separated and stays continuous near a tie. This is a standard sigmoid property applied to the present supervision, not a new universal consistency theorem.

Finally, suppose the gate parameters $\phi$ are not shared with the expert or backbone parameters $\theta_e$. Detaching the complete gate input, target and weight gives

$$
\nabla_{\theta_e}\mathcal L_{reg}=0.
\tag{T3}
$$

**Proof.** Full-input stop-gradient removes the gate-input path to $\theta_e$, and detaching the target and weight removes their paths, including the R12 denominator. Clipping and the graph-zero branch do not restore those dependencies. Hence the regret term has no path to expert parameters. This local property neither freezes the backbone under the other losses nor guarantees a nonzero gate-parameter gradient: clipping, a zero Jacobian or batch cancellation can prevent an update. Detaching only targets and weights would leave the gate-input path open.

Routing regret is not classification regret. Even with fixed experts, the optimum of a label-weighted soft-target objective need not minimize conditional fused negative log-likelihood (NLL). Appendix A gives the existing analytical counterexample and distinguishes the population objective from the implemented batch loss. We use T1-T3 to explain measurable mechanisms, not to promise generalization or class-accuracy improvements.

#### 2.5.2. Entropy-Regularized Target and Its Surrogate

The soft target in R11 has an entropy-regularized interpretation. For a fixed labelled sample and temperature $T>0$ (a scalar, not the target-role index), consider

$$
J_T(t)=t\ell_d+(1-t)\ell_m
+T[t\log t+(1-t)\log(1-t)],\quad t\in[0,1].
\tag{T4}
$$

Using $0\log0=0$, its interior derivatives are

$$
J_T'(t)=\ell_d-\ell_m+T\log\frac{t}{1-t},\qquad
J_T''(t)=\frac{T}{t(1-t)}>0.
\tag{T5}
$$

Strict convexity and the endpoint derivative limits give the unique solution $t^*=\sigma((\ell_m-\ell_d)/T)$. Setting $T=T_r$ recovers R11. This is a two-expert instance of standard entropy-regularized selection; regularized probability mappings are discussed by Niculae and Blondel [17]. The derivation explains our training target rather than claiming a new entropy principle.

Writing $H(t)=-t\log t-(1-t)\log(1-t)$ for Bernoulli entropy, substitution of the optimum gives two distinct KL identities:

$$
J_T(t)-J_T(t^*)=T D_{KL}(\operatorname{Ber}(t)\Vert\operatorname{Ber}(t^*)),
\tag{T6}
$$

$$
\operatorname{BCE}(g,t^*)-H(t^*)
=D_{KL}(\operatorname{Ber}(t^*)\Vert\operatorname{Ber}(g)).
\tag{T7}
$$

They have the same pointwise minimizer but different KL directions, objectives and gradients. BCE imitates the oracle target; it is not an equivalent implementation of directly minimizing $J_T$. Likewise, the linear expert loss in T4 differs from the log loss of fused probabilities. A finite-capacity gate shared across samples need not attain every samplewise optimum. At an expert tie, $w=0$, so the regret term does not uniquely force $g=1/2$.

#### 2.5.3. Classification Capacity of Fixed-Endpoint Fusion

Consider $q_\rho=(1-\rho)q_0+\rho q_1$, $\rho\in[0,1]$, with both endpoints fixed for each image. If both endpoints have the same unique winning class $k$, then both margins against every $j\ne k$ are positive. Therefore $(1-\rho)(q_{0,k}-q_{0,j})+\rho(q_{1,k}-q_{1,j})>0$: scalar interpolation cannot change that winning class. Correctness can change only on endpoint-disagreement images. Summing their indicators and applying the triangle inequality proves the finite-sample bound

$$
|\operatorname{Acc}(q_\rho)-\operatorname{Acc}(q_0)|
\le \frac1n\sum_{i=1}^n
\mathbf1[\arg\max q_{0,i}\ne\arg\max q_{1,i}].
\tag{T8}
$$

The same argument applies if the scalar weight varies by image. Tie handling must be specified if uniqueness is dropped. Taking $q_0$ as the fallback, target-recall improvement can occur only among fallback-missed targets whose endpoint decisions disagree. This fixed-endpoint limit does not cover retraining the experts or applying the verifier correction afterwards. Nor does it exclude correct fusion when both individual experts are wrong but disagree. It explains why the small disagreement set in Section 3.2 restricts opportunities for a routing-only classification gain.

![Figure 3. Exact decomposition of routing regret.](../../../outputs/paper_figures_v3/fig_rsg_exact_regret_decomposition.png)

**Figure 3.** Analytical relationship between $u=\delta d/M$ and $r=-\log(1-u)$, with $r=u$ as a first-order reference, and sensitivity to gate deviation at four fixed $d/M$ ratios. NLL differences on the vertical axis use natural logarithms and are measured in nat. Annotations summarize nine previously archived checkpoint replays containing 10,242 image evaluations: the maximum identity residual was $8.44\times10^{-7}$ against tolerance $2\times10^{-6}$. The curves illustrate the equation; replay checks establish finite-precision consistency, not new accuracy evidence.

### 2.6. Implementation and Statistical Analysis

Eighteen archived environment records cover the two matched methods, three seeds and three protocols. The gate hidden dimension and contrastive embedding dimension are 128. Coefficients are $\lambda_d=0.25$, $\lambda_s=0.50$, $\lambda_c=0.10$, $\lambda_v=0.50$, $\lambda_{con}=0.10$ and $\lambda_g=0.10$. Temperatures are $T_r=0.20$, $T_w=0.50$ and $T_{con}=0.10$. Both verifier thresholds are 0.50 and both penalty strengths are one. Verifier features remain coupled to the backbone. The matched HRGV reference sets $\lambda_g=0$ and does not detach the gate input; therefore, the main comparison evaluates a training strategy with two changed settings, not the causal effect of one loss term alone.

The inspected records identify CUDA execution and PyTorch 2.12.1+cu130. They do not establish every historical batch size, optimizer setting, input-transform parameter, GPU model or full dependency lock. A bounded follow-up audit of archived commands, protocol notes and the available ResNet50 console logs did not recover these missing per-run settings. The 18 environment-file hashes still matched the archived snapshot. Training instructions for earlier CNN baselines are not execution receipts for the RSG runs; current source defaults and later hardware records are not substituted for missing values. The [reproducibility record](../reproducibility_materials.md) and Supplementary Note S2 distinguish recorded parameters from remaining gaps. Exact run-by-run reconstruction is therefore not yet established.

Accuracy, macro F1, target recall and class-specific interference-to-target rates are computed from final predictions $q$. Each interference rate uses the corresponding true interference class as its denominator; it is not contamination among accepted targets. Routing regret is measured before verification on $p_f$, in nat. The probability-oracle agreement metric compares $\mathbf1[g\ge0.5]$ with $g_o$ only among images where exactly one expert's argmax prediction is correct. It does not necessarily measure selection of the classification-correct expert. A separate hard expert-choice accuracy oracle uses the union of expert-correct events and is not a universal upper bound for continuous fusion or the verified final network.

Results report three-seed means and sample standard deviations. Paired effects are calculated within seeds and then averaged. The archived two-stage bootstrap first resamples three seeds with replacement, then resamples duplicate-image groups with replacement within true-role strata for each sampled seed. Both models share each draw and all images in a sampled group remain together. Metrics are computed per sampled seed before averaging; predictions are not pooled as three times as many independent images. Intervals are the 2.5th and 97.5th percentiles. Fixed-split, photographer-holdout and second-backbone routing comparisons use 2,000, 5,000 and 2,000 resamples, respectively. Three seeds give limited information about training variability. Photographer holdout is a split design, not photographer-level bootstrap sampling, and these intervals are not guarantees for new industrial domains. Component intervals are not presented as multiplicity-adjusted simultaneous tests.

The same test groups are evaluated across seeds, so this dependence is not established to be purely nested by the two-stage implementation alone. Owen and Eckles analyze bootstrap weighting for crossed random-effects arrays [18]. Their variance results for means do not certify nominal coverage for our three-seed nonlinear metrics or the archived resampling scheme. We interpret the intervals as protocol-specific uncertainty summaries, not as a proved coverage guarantee.

## 3. Results

### 3.1. Historical Baseline Context

The archived development sequence provides context for the matched routing comparison (Table 2). All rows concern the same fixed public-image split and the same three seed identifiers, but the earlier models change supervision and architecture as well as the method. They are not single-component RSG ablations. The role-aware precursor adds a binary auxiliary head and targeted contrast; the hierarchical precursor also predicts mineral species and constrains agreement with the role head. Neither precursor contains the full HRGV routing and verification mechanism.

The weighted Focal Loss baseline adapts the modulating-loss formulation of Lin et al. [19] to the archived classification setting; it is not a new loss contribution. Earlier baseline summaries name AdamW, whose decoupled weight-decay formulation is due to Loshchilov and Hutter [20]. These citations identify established components, not the missing execution settings discussed in Section 2.6.

**Table 2.** Historical fixed-split baseline overview. Entries are archived means +/- sample standard deviations across seeds 20260727, 20260728 and 20260729, in percent; 5,961/1,284/1,284 training/validation/test images. Only the first row uses ResNet50; all other rows use EfficientNet-B0. These are retrospective descriptive comparisons, not a newly harmonized benchmark or a claim of significant superiority. The matched HRGV/RSG pair is repeated from Table 3 for orientation.

| Model or training strategy | Accuracy | Macro F1 |
|---|---:|---:|
| ResNet50, weighted cross-entropy | 74.84 +/- 1.56 | 72.06 +/- 0.92 |
| EfficientNet-B0, weighted cross-entropy | 74.69 +/- 1.28 | 72.87 +/- 1.21 |
| EfficientNet-B0, weighted Focal Loss | 75.21 +/- 0.74 | 73.22 +/- 0.83 |
| Role-aware binary/contrastive precursor | 74.79 +/- 0.84 | 73.02 +/- 1.09 |
| Species-role hierarchical precursor | 75.42 +/- 2.59 | 73.41 +/- 2.40 |
| Coupled residual HRGV | 76.48 +/- 0.23 | 74.59 +/- 0.34 |
| RSG-HRGV | 76.45 +/- 0.98 | 74.76 +/- 0.90 |

The table places the existing method within its development sequence; it does not isolate the effect of regret supervision relative to ordinary CNN training. Historical notes state matched settings within the earlier comparisons, but complete per-run training provenance has not been recovered. The original plain-CNN runs did not retain per-image predictions according to the HRGV experiment record, so no retrospective paired image-level interval is asserted for those rows. Seed standard deviations alone do not test a difference. The evidential basis for the routing contribution remains the matched comparisons in Tables 3-5, whose overall classification intervals include zero. Supplementary Note S3 provides the source map and the limits of this baseline overview.


### 3.2. Fixed-Split Routing and Final Classification

RSG-HRGV reduced mean routing regret relative to matched HRGV, while overall classification differences remained uncertain (Table 3). The regret difference was -0.0177 nat, with a 95% interval of [-0.0286, -0.0069]. Accuracy, macro F1, target recall and the two interference-rate intervals crossed zero. Conditional probability-oracle agreement increased by 12.02 percentage points in the three-seed means, but this metric is not a direct count of classification corrections.

**Table 3.** Fixed-split comparison. RSG: regret-supervised gating; HRGV: hierarchical risk-gated verification. Entries are mean +/- sample standard deviation across three seeds. Classification columns and oracle agreement are percentages; routing regret is in nat. T denotes the target proxy role; Ti and Met denote the two interference roles. Agreement is conditional on exactly one expert being classification-correct.

| Method | Accuracy | Macro F1 | Target recall | Ti to T | Met to T | Probability-oracle agreement | Routing regret / nat |
|---|---:|---:|---:|---:|---:|---:|---:|
| HRGV | 76.48 +/- 0.23 | 74.59 +/- 0.34 | 72.38 +/- 3.22 | 9.16 +/- 1.13 | 11.55 +/- 1.18 | 45.99 +/- 4.82 | 0.0986 +/- 0.0096 |
| RSG-HRGV | 76.45 +/- 0.98 | 74.76 +/- 0.90 | 72.91 +/- 1.38 | 8.42 +/- 1.54 | 11.17 +/- 0.87 | 58.01 +/- 1.76 | 0.0809 +/- 0.0017 |

The direct expert, mapped expert and final RSG output obtained fixed-split mean accuracies of 75.96%, 76.64% and 76.45%, respectively. Their hard expert-choice accuracy oracle was 78.71%. The experts disagreed in argmax class on 5.61% of images, and exactly one expert was correct on 4.83%. This leaves a limited disagreement subset for routing diagnosis and does not establish superiority over the mapped expert. Figure 4 separates expert performance, final performance and oracle diagnostics rather than treating them as interchangeable evidence.

![Figure 4. Expert diagnostics.](../figures_2026-11-08/fig_rsg_expert_diagnostics.png)

**Figure 4.** Three-seed summaries of expert and final accuracies, expert disagreement, and conditional agreement with the true-class-probability oracle. The hard expert-choice accuracy oracle uses true labels and cannot be deployed. It is not an upper bound for every continuous fusion. The conditional agreement panel is not the proportion of classification-correct expert selections. Final accuracy is measured after verification. Corresponding uncertainty intervals were not present in the source summaries and are not reconstructed here.

### 3.3. Photographer Holdout and Backbone Portability

Under photographer holdout, routing regret decreased by 0.0353 nat, with a 95% interval of [-0.0475, -0.0217] (Tables 4 and 5). Macro F1 and target recall increased in mean, but their intervals crossed zero. Metallic-interference acceptance increased from 11.88% to 14.19%, illustrating that a routing improvement does not imply uniformly better role decisions.

**Table 4.** Photographer-holdout comparison. Units and aggregation match Table 3; its three formal seeds differ from the fixed-split protocol as specified in Section 2.1.

| Method | Accuracy | Macro F1 | Target recall | Ti to T | Met to T | Probability-oracle agreement | Routing regret / nat |
|---|---:|---:|---:|---:|---:|---:|---:|
| HRGV | 71.20 +/- 0.69 | 68.99 +/- 1.17 | 71.25 +/- 6.31 | 12.69 +/- 1.83 | 11.88 +/- 3.96 | 45.19 +/- 8.34 | 0.1177 +/- 0.0063 |
| RSG-HRGV | 71.47 +/- 1.14 | 69.25 +/- 0.99 | 72.04 +/- 2.64 | 11.40 +/- 2.10 | 14.19 +/- 3.02 | 53.69 +/- 4.02 | 0.0824 +/- 0.0080 |

The matched ResNet50 comparison reproduced the direction of the routing effect, with a difference of -0.0333 nat and a 95% interval of [-0.0486, -0.0198]. This is evidence for the mechanism on a second convolutional backbone, not proof of performance gains on arbitrary architectures. Across separately trained models, the reference expert probabilities also change; these effect sizes do not isolate a fixed-expert gate improvement or directly measure absolute NLL improvement.

**Table 5.** Mean routing-regret differences, RSG minus matched HRGV. Each protocol has three seeds. These protocol-specific estimates are not pooled into a common effect.

| Protocol | Difference / nat | 95% paired interval / nat | Bootstrap resamples |
|---|---:|---|---:|
| Fixed split, EfficientNet-B0 | -0.0177 | [-0.0286, -0.0069] | 2000 |
| Photographer holdout, EfficientNet-B0 | -0.0353 | [-0.0475, -0.0217] | 5000 |
| Fixed split, ResNet50 | -0.0333 | [-0.0486, -0.0198] | 2000 |

![Figure 5. Conditional properties and routing effects.](../figures_2026-11-08/fig_rsg_routing_evidence_nat.png)

**Figure 5.** Conditional routing properties and archived paired routing-regret effects. Points show RSG minus HRGV and bars show the existing 95% paired cluster-bootstrap intervals, in nat. The fixed-split, photographer-holdout and second-backbone comparisons used 2,000, 5,000 and 2,000 resamples. These results do not establish overall classification superiority, a loss-only causal effect, or priority over all previous routing theory.

Figure 6 shows where the final role errors occur. On the fixed split, target-to-titanium confusion remained substantial (15.8% for HRGV and 16.6% for RSG), despite a lower mean titanium-to-target rate under RSG. Gangue had the highest diagonal percentage and metallic interference the lowest under both protocols. Under photographer holdout, metallic-to-target errors increased from 11.9% to 14.2%, while titanium-to-target errors decreased from 12.7% to 11.4%. These descriptive patterns expose different error directions that a single accuracy or routing-regret value cannot summarize; they do not establish cellwise statistical differences.

![Figure 6. Matched final-output confusion matrices.](results_materials_20261202/confusion_comparison.png)

**Figure 6.** Final post-verification confusion matrices for HRGV and RSG-HRGV with EfficientNet-B0: (a,b) fixed split and (c,d) photographer holdout. Rows are true roles and columns predicted roles: T, target proxy; Ti, titanium-bearing interference; G, gangue; Met, metallic interference. Each matrix is normalized by true-class support within each run, then averaged over its three formal seeds; entries are percentages rounded to one decimal and may not sum to exactly 100 after rounding. Both protocols share the 0-100% color scale. The fixed-split test cohort contains 1,284 images (251/491/366/176 by row); holdout contains 846 (211/310/224/101). The same cohort is evaluated at each seed, not treated as three times as many independent images. Fixed seeds are 20260727/20260728/20260729; holdout seeds are 20260727/20260729/20260730. No best-seed selection or cellwise confidence intervals are used.

### 3.4. Component Contributions and Trade-offs

The HRGV ablations distinguish evidence organization from verification effects (Table 6). Removing the role-aware contrast term reduced mean accuracy and macro F1. For complete HRGV minus this ablation, paired differences were 1.09 percentage points in accuracy (95% interval [0.08, 2.15]) and 1.08 points in macro F1 ([0.12, 2.06]). This supports that component in the tested configuration, not superiority of all role-aware losses over every general hard-example loss.

**Table 6.** Existing HRGV component ablations on the fixed split. Values are mean +/- sample standard deviation, in percent. This table concerns the HRGV reference family, not RSG-specific component replacements.

| Configuration | Accuracy | Macro F1 | Target recall | Ti to T | Met to T |
|---|---:|---:|---:|---:|---:|
| Coupled residual HRGV | 76.48 +/- 0.23 | 74.59 +/- 0.34 | 72.38 +/- 3.22 | 9.16 +/- 1.13 | 11.55 +/- 1.18 |
| Equal-weight fusion | 75.91 +/- 0.29 | 74.01 +/- 0.33 | 73.04 +/- 2.99 | 9.78 +/- 1.47 | 12.31 +/- 2.37 |
| No role-aware contrast | 75.39 +/- 0.86 | 73.51 +/- 0.56 | 71.05 +/- 2.65 | 9.78 +/- 2.74 | 10.98 +/- 2.15 |
| Detached-verifier residual HRGV | 74.71 +/- 1.56 | 72.99 +/- 2.15 | 75.03 +/- 4.30 | 10.05 +/- 0.62 | 13.64 +/- 2.05 |
| Gate only, no verifiers | 76.74 +/- 0.65 | 74.91 +/- 0.41 | 74.37 +/- 0.83 | 9.78 +/- 1.47 | 11.74 +/- 0.87 |
| Earlier multiplicative verification | 75.91 +/- 0.83 | 74.25 +/- 1.02 | 71.05 +/- 1.80 | 9.91 +/- 1.05 | 12.12 +/- 0.87 |

Learned fusion improved mean macro F1 by 0.58 points relative to equal weights, but the corresponding paired interval crossed zero. Verification reduced mean titanium and metallic interference-to-target rates relative to gate-only prediction while reducing target recall by approximately 1.99 points. The isolated-verifier configuration increased mean recall but worsened accuracy, macro F1 and the two interference rates. These observations are compatible with a risk trade-off, not cost-free enhancement.

RSG-specific replacements test three choices in the supervision mechanism (Figure 7), separately from the HRGV architectural ablations in Table 6. Replacing soft targets with hard probability-oracle targets increased routing regret by 0.0194 nat (95% interval [0.0130, 0.0260]), whereas its macro-F1 difference was -0.20 percentage points ([-1.46, 0.99]). Removing gap weights changed regret by -0.0020 nat ([-0.0062, 0.0012]) and macro F1 by -0.99 points ([-3.31, 0.87]); neither interval established a benefit from weighting. Removing the stop-gradient from the shared gate input reduced regret by 0.0051 nat (difference -0.0051; interval [-0.0085, -0.0016]), whereas macro F1 decreased by 1.58 points with an interval of [-4.10, 0.35]. All three macro-F1 intervals cross zero. Thus, the soft-target result supports the tested routing-supervision choice, but the weighting and isolation results do not establish uniformly better final classification. Local gradient isolation remains an exact graph property rather than a universally beneficial performance rule.

![Figure 7. RSG mechanism ablations and paired uncertainty.](results_materials_20261202/rsg_mechanism_ablation.png)

**Figure 7.** RSG-specific replacements on the fixed split, using the three formal seeds 20260727/20260728/20260729. Points show replacement minus complete RSG; bars reproduce archived 95% percentile intervals from 2,000 two-stage paired bootstrap resamples (Section 2.6), without new resampling or multiplicity adjustment. (a) Pre-verification routing-regret difference in nat; negative values favor the replacement. (b) Final macro-F1 difference in percentage points; positive values favor the replacement. Hard target replaces the entropy-regularized soft target (R11; T2, T4-T5), no gap weights removes its sample weighting (R11-R12), and coupled gradient removes complete gate-input detachment (T3). This last switch restores both the regret-loss path and the final classification-loss path through the gate input. Its measured effect cannot be attributed to the regret gradient alone.

### 3.5. Formula Checks and Negative Diagnostics

Nine previously archived checkpoint replays, spanning three protocols and 10,242 image evaluations, checked the exact decomposition, regret upper bound and soft-target bound. With a float32 probability floor of $1.19\times10^{-7}$ and tolerance $2\times10^{-6}$, their maximum residuals were $8.44\times10^{-7}$, $9.41\times10^{-8}$ and $5.94\times10^{-8}$, respectively, with zero violations. The ResNet50 subset covered 3,852 evaluations. Repeated image evaluations are not 10,242 independent physical specimens. These checks corroborate numerical implementation of the conditional formulas; they do not prove novelty or statistical effectiveness.

Figure 8 connects these conditional statements to the archived diagnostic strata. The local T1 upper bound is close to mean observed regret in the lower strata and becomes looser in the upper stratum. Ranking by the expert log-probability margin yields decreasing soft-target deviation, as specified by T2. These trends describe the quantities used to construct the strata; they are not independent evidence that the ranking predicts unseen error or that RSG improves classification. In particular, the right panel concerns the analytically constructed target $g^*$, not the learned gate $g(x)$ or its calibration.

![Figure 8. Archived stratified diagnostics of the T1 and T2 bounds.](dataset_materials_20261130/rsg_mechanism_diagnostics.png)

**Figure 8.** Descriptive diagnostics from nine archived RSG checkpoint replays, re-plotted without new inference or regrouping. (a) Mean routing regret and local upper bound $B_i^{loc}=\delta_i d_i/\min(a_i,b_i)$, ranked by that bound; the vertical axis is logarithmic and measured in nat. (b) Mean soft-target deviation $|g^*-g_o|$ and its exponential bound, ranked by $|\log a-\log b|$; both are dimensionless. Each panel uses its own protocol-specific thirds, so the memberships need not coincide. Each third contains 1,284 image evaluations for the fixed split, 846 for photographer holdout and 1,284 for ResNet50, pooled across three runs per protocol. Points are archived descriptive means, not seed-level uncertainty estimates; connecting lines guide reading and no confidence intervals are implied. The fixed and ResNet50 protocols reuse the same test-image cohort. The figure illustrates conditional numerical relationships, not a new performance comparison or generalization guarantee.

Descriptive stratification by the local upper bound separated low- and high-regret samples. This is a mechanism diagnostic because the bound already contains the gate deviation and expert gap; it is not an independent discovery of a new error class. Fixed-expert equal-weight substitutions produced inconsistent NLL directions across nine archived comparisons, and fixed-expert gate retraining did not establish a stable overall advantage. In a separate out-of-sample routing confirmation, NLL decreased by 0.014040 nat relative to equal weights but target recall decreased by 2.476 percentage points, exceeding its preset one-point harm limit. That candidate was not promoted into the main method. These negative results constrain attribution and are retained in Supplementary Note S1 and the development archive.

## 4. Discussion

The central finding is a separation between routing quality and classification quality. Soft supervision from true-class expert losses lowered the defined routing regret across the fixed split, photographer holdout and a second backbone. Yet accuracy and macro F1 did not show a stable paired improvement. Probability calibration is another distinct question, studied explicitly by Guo et al. [21]; lower routing regret here does not establish calibration gains. A method paper on this result should explain what its mechanism controls, rather than describe every lower intermediate loss as better mineral recognition.

Three observations help interpret this separation. First, the two experts disagreed in class on only a small fraction of images. For fixed endpoints that predict the same unique class, scalar convex fusion cannot change that class; Section 2.5.3 states the corresponding finite-sample capacity bound. Second, the oracle is defined by true-class probability rather than argmax correctness, so improved oracle agreement need not create a correct classification. Third, verification can reverse which expert assigns more probability to a true non-target role (R8b); separately, Table 6 shows a trade-off between interference acceptance and target recall. Consequently, pre-verification routing and final role decisions require separate reporting.

Theoretical analysis adds explanatory precision but not a general guarantee. The exact decomposition identifies the relevant probability geometry. The sigmoid bound explains the soft target, and stop-gradient specifies which optimization path is isolated. Their mathematical validity is distinct from the empirical value of the selected weight, the capacity of a shared gate to learn samplewise targets, and the novelty of the overall construction. The conditional population counterexample further rules out a universal equivalence between soft-target supervision and fused NLL minimization. We therefore do not claim a new convergence, calibration or generalization theorem.

For mineral-image research, the task-specific contribution lies in comparing species-derived and role-level evidence under a traceable protocol. This differs from identifying all associated minerals [1], rejecting unknown species [2], or combining multiple pretrained backbones [4]. It does not replace these approaches. The four roles deliberately aggregate mineral names for a proxy recognition question; they cannot determine phase composition, grade, liberation or a plant-specific treatment action.

Several limitations remain material. The images depict public specimens rather than conveyor particles. Labels may describe a page theme rather than the dominant visible mineral. Genuine titanomagnetite coverage is limited, and ordinary magnetite is only a proxy. Photographer holdout reduces one source of dependence but does not establish cross-mine or industrial transfer. Repeated use of the historical fixed test set for diagnosis also limits a prospective interpretation of that protocol. Only three training seeds enter each formal comparison. Finally, incomplete historical training and hardware records restrict exact reproducibility; publishing code and configuration excerpts does not remove those gaps.

Stage-conditioned decisions, independent out-of-distribution evaluation and the unvalidated nonlinear residual candidates remain future research. No process-stage labels, chemical grades, recovery measurements or assay costs are available to validate such claims here. They are not included among the completed contributions of this article.

## 5. Conclusions

RSG-HRGV-Net supplies explicit regret supervision for choosing between direct role evidence and species-mapped evidence in a public mineral-image proxy task. Conditional analysis connects the gate to a measurable routing loss and explains why that loss is not interchangeable with final classification performance. Matched three-seed comparisons support lower routing regret under the fixed split, photographer holdout and a second backbone, while stable overall classification gains remain unestablished. The role-aware contrast component has supporting classification evidence within HRGV, and verification exposes a target-recall trade-off. These findings support a bounded mechanism study, not stronger convolutional expressivity, ore-grade prediction or validated industrial recovery.

## Supplementary Materials

[Supplementary Notes S1-S3](supplementary_notes_en.md) contain supporting development diagnostics, reproducibility records and historical baseline provenance. The network equations, loss definitions and short conditional proofs are in Section 2; the analytical counterexample is in Appendix A of this same manuscript. Linked repository records provide an audit trail, while the supporting notes state the comparisons and their limitations directly.

## Author Contributions

[AUTHOR INPUT REQUIRED: assign actual CRediT roles, confirm author order and obtain approval of the final manuscript from all authors.]

## Funding

[AUTHOR INPUT REQUIRED: funding bodies, grant numbers, institutional support and publication funding. Do not infer that there was no funding.]

## Data Availability Statement

The project repository contains code, image manifests, split records and archived analysis materials: https://github.com/bobking88/4-. Raw Mindat photographs are not redistributed in this manuscript package because access and reuse depend on their source permissions. Links and metadata support provenance but do not guarantee continued availability or permission to redistribute every image. Model weights and a complete run-specific environment are not supplied by this package. [AUTHOR CHECK REQUIRED: verify the accessible artifact inventory and freeze the release identifier before submission.]

## Acknowledgments and AI Assistance

[AUTHOR CHECK REQUIRED: finalize the following disclosure after checking the complete project history.] OpenAI Codex/ChatGPT assisted with research discussions, software and documentation preparation, mathematical exposition, and manuscript drafting and translation. This assistance went beyond superficial language editing. The exact product/model versions, prompts or prompt summaries, scope of code and analysis assistance, and human verification procedures must be documented before submission. This draft does not assert that all authors have already verified every output or approved the manuscript. AI tools are not authors.

## Conflicts of Interest

[AUTHOR INPUT REQUIRED: actual conflicts and any funder role. Do not insert an unverified no-conflict declaration.]

## Appendix A. Soft-Target BCE and Fused NLL Have Different Optima

Fix $x$ and the expert vectors $a_y=p_d(y\mid x)$ and $b_y=p_m(y\mid x)$. Let $\pi_y$ be the true conditional label distribution, and let $t_y,w_y$ be the label-dependent soft target and weight from R11. For positive total weight, the population-ratio objective is

$$
Q_x(g)=\frac{\sum_y\pi_yw_y[-t_y\log g-(1-t_y)\log(1-g)]}
{\sum_y\pi_yw_y}.
\tag{A1}
$$

Writing $\mu_x=\sum_y\pi_yw_yt_y/\sum_y\pi_yw_y$ gives

$$
Q_x'(g)=\frac{g-\mu_x}{g(1-g)},\qquad g^*_{BCE}=\mu_x.
\tag{A2}
$$

The minimizer is unique for $0<\mu_x<1$; all-zero weights impose no gate constraint. This population ratio is not, without further justification, the expectation of the random batch-normalized R12 loss. Meanwhile,

$$
R_x(g)=-\sum_y\pi_y\log[b_y+g(a_y-b_y)],\qquad
R_x'(g)=-\sum_y\frac{\pi_y(a_y-b_y)}{b_y+g(a_y-b_y)}.
\tag{A3}
$$

The two optimality conditions generally differ. The existing four-role counterexample uses

$$
\pi=(.4,.4,.1,.1),\quad a=(.72,.08,.1,.1),\quad b=(.48,.32,.1,.1),
\quad T_r=.2,\quad T_w=.5.
\tag{A4}
$$

Its archived $g^*_{BCE}$ is 0.3567875763. For $g\in[0,1]$, the first two fused probabilities are $p_1=.48+.24g$ and $p_2=.32-.24g$, with $p_1>p_2$. Therefore

$$
R_x'(g)=.096(1/p_2-1/p_1)>0,
\tag{A5}
$$

and the fused-NLL minimum is at $g^*_{NLL}=0$, not $g^*_{BCE}$. Archived NLL values are 1.2098784019 and 1.2687837736 nat, respectively, a difference of 0.0589053717 nat. These numbers are transcribed from the existing [theory appendix](../theoretical_appendix.md), not recomputed for this translation. The derivative proves the optimum; the previously archived grid check is only a numerical cross-check.

This counterexample excludes an unconditional NLL-consistency claim for the isolated soft-target objective. It does not identify the true mineral-image conditional distribution or show that the full multi-loss network must degrade. Changing the supervision split alone cannot remove the algebraic non-equivalence.

## References

1. Wu, B.; Ji, X.; He, M.; Yang, M.; Zhang, Z.; Chen, Y.; Wang, Y.; Zheng, X. Mineral Identification Based on Multi-Label Image Classification. *Minerals* **2022**, *12*, 1338. https://doi.org/10.3390/min12111338.
2. Ji, X.; Liang, K.; Yang, Y.; Yang, M.; He, M.; Zhang, Z.; Zeng, S.; Wang, Y. Identifying Minerals from Image Using Out-of-Distribution Artificial Intelligence-Based Model. *Minerals* **2024**, *14*, 627. https://doi.org/10.3390/min14060627.
3. Nesteruk, S.; Agafonova, J.; Pavlov, I.; Gerasimov, M.; Latyshev, N.; Dimitrov, D.; Kuznetsov, A.; Kadurin, A.; Plechov, P. MineralImage5k: A Benchmark for Zero-Shot Raw Mineral Visual Recognition and Description. *Computers & Geosciences* **2023**, *178*, 105414. https://doi.org/10.1016/j.cageo.2023.105414.
4. Zhang, D.; Qian, X.; Shi, C.; Zhang, Y.; Qian, Y.; Zhou, S. Iron Ore Image Recognition Through Multi-View Evolutionary Deep Fusion Method. *Future Internet* **2025**, *17*, 553. https://doi.org/10.3390/fi17120553.
5. Zeng, X.; Xiao, Y.; Ji, X.; Wang, G. Mineral Identification Based on Deep Learning That Combines Image and Mohs Hardness. *Minerals* **2021**, *11*, 506. https://doi.org/10.3390/min11050506.
6. Wan, C.; Ji, X.; Yang, M.; He, M.; Zhang, Z.; Zeng, S.; Wang, Y. Mineral image recognition based on progressive deep learning across different granularity levels. *Earth Science Frontiers* **2024**, *31*, 112-118. https://doi.org/10.13745/j.esf.sf.2024.5.1. (In Chinese).
7. Bertinetto, L.; Mueller, R.; Tertikas, K.; Samangooei, S.; Lord, N.A. Making Better Mistakes: Leveraging Class Hierarchies with Deep Networks. In *Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*; **2020**. https://openaccess.thecvf.com/content_CVPR_2020/papers/Bertinetto_Making_Better_Mistakes_Leveraging_Class_Hierarchies_With_Deep_Networks_CVPR_2020_paper.pdf.
8. Jacobs, R.A.; Jordan, M.I.; Nowlan, S.J.; Hinton, G.E. Adaptive Mixtures of Local Experts. *Neural Computation* **1991**, *3*, 79-87. Author-hosted text: https://www.cs.toronto.edu/~fritz/absps/jjnh91.pdf.
9. Li, W.; Wang, D.; Ding, Z.; Sohrabizadeh, A.; Qin, Z.; Cong, J.; Sun, Y. Hierarchical Mixture of Experts: Generalizable Learning for High-Level Synthesis. *Proceedings of the AAAI Conference on Artificial Intelligence* **2025**, *39*, 18476-18484. https://doi.org/10.1609/aaai.v39i17.34033.
10. Liang, Y.; Meng, F.; Zhou, J. THOR-MoE: Hierarchical Task-Guided and Context-Responsive Routing for Neural Machine Translation. In *Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics*; **2025**; pp. 21433-21445. https://doi.org/10.18653/v1/2025.acl-long.1040.
11. Dann, C.; Mansour, Y.; Marinov, T.V.; Mohri, M. Principled Model Routing for Unknown Mixtures of Source Domains. *Advances in Neural Information Processing Systems* **2025**, *38*. https://doi.org/10.52202/085713-1356.
12. Mozannar, H.; Sontag, D. Consistent Estimators for Learning to Defer to an Expert. *Proceedings of Machine Learning Research* **2020**, *119*, 7076-7087. https://proceedings.mlr.press/v119/mozannar20b.html.
13. Roberts, D.R.; Bahn, V.; Ciuti, S.; Boyce, M.S.; Elith, J.; Guillera-Arroita, G.; Hauenstein, S.; Lahoz-Monfort, J.J.; Schröder, B.; Thuiller, W.; Warton, D.I.; Wintle, B.A.; Hartig, F.; Dormann, C.F. Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure. *Ecography* **2017**, *40*, 913-929. https://doi.org/10.1111/ecog.02881.
14. Tan, M.; Le, Q. EfficientNet: Rethinking Model Scaling for Convolutional Neural Networks. *Proceedings of Machine Learning Research* **2019**, *97*, 6105-6114. https://proceedings.mlr.press/v97/tan19a.html.
15. He, K.; Zhang, X.; Ren, S.; Sun, J. Deep Residual Learning for Image Recognition. In *Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*; **2016**; pp. 770-778. https://openaccess.thecvf.com/content_cvpr_2016/html/He_Deep_Residual_Learning_CVPR_2016_paper.html.
16. Khosla, P.; Teterwak, P.; Wang, C.; Sarna, A.; Tian, Y.; Isola, P.; Maschinot, A.; Liu, C.; Krishnan, D. Supervised Contrastive Learning. *Advances in Neural Information Processing Systems* **2020**, *33*. https://proceedings.neurips.cc/paper/2020/hash/d89a66c7c80a29b1bdbab0f2a1a94af8-Abstract.html.
17. Niculae, V.; Blondel, M. A Regularized Framework for Sparse and Structured Neural Attention. *Advances in Neural Information Processing Systems* **2017**, *30*. https://proceedings.neurips.cc/paper_files/paper/2017/file/2d1b2a5ff364606ff041650887723470-Paper.pdf.
18. Owen, A.B.; Eckles, D. Bootstrapping data arrays of arbitrary order. *The Annals of Applied Statistics* **2012**, *6*, 895-927. https://doi.org/10.1214/12-AOAS547.
19. Lin, T.-Y.; Goyal, P.; Girshick, R.; He, K.; Dollár, P. Focal Loss for Dense Object Detection. In *Proceedings of the IEEE International Conference on Computer Vision (ICCV)*; **2017**; pp. 2980-2988. https://openaccess.thecvf.com/content_iccv_2017/html/Lin_Focal_Loss_for_ICCV_2017_paper.html.
20. Loshchilov, I.; Hutter, F. Decoupled Weight Decay Regularization. In *Proceedings of the International Conference on Learning Representations (ICLR)*; **2019**. https://openreview.net/forum?id=Bkg6RiCqY7. Author version: https://arxiv.org/abs/1711.05101.
21. Guo, C.; Pleiss, G.; Sun, Y.; Weinberger, K.Q. On Calibration of Modern Neural Networks. *Proceedings of Machine Learning Research* **2017**, *70*, 1321-1330. https://proceedings.mlr.press/v70/guo17a.html.
