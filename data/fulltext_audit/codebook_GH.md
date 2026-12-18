# Codebook for the eight-facet taxonomy of multimodal grounding (Stage 3, v1.1)

The codebook gives the operational definition of every value of facets A–H, decision rules for borderline cases, and the precedence rules for the single-label facet E. A work is coded from what the paper **does** (task definition, method, experiments), not from its related-work discussion. Facets A–D, F, G, H are multi-label; facet E is single-label.

Notation (Sect. 2 of the survey): a scene X = {x^(m)}, a query q = (ι, Q) with referring intent ι and query signals Q, a referent set R* ⊆ Ω with |R*| = K ∈ {0, 1, …}, and a model f_θ(X, q) = (Ŷ, a, e) with predictions Ŷ, abstention flag a and evidence e.

---

## Admission test (applied before coding)

A work is a **grounding work** if its task satisfies all four criteria:
- **C1 query-conditional:** with X fixed, changing the referent in q changes the output.
- **C2 explicit localisation:** the output indexes the target signal (point, box, mask, interval, tube, 3D region).
- **C3 cross-modal or cross-instance:** the query and target differ in modality, or are different instances (exemplar → image).
- **C4 defined referent set:** the ground truth is a set R* with |R*| ∈ {0, 1, …, K}.

Three further kinds of work are admitted as `analysis` or `dataset` even though they propose no grounding model: (i) works that study the reliability, evaluation or interpretability of an admitted task; (ii) works that use a grounding output to verify or calibrate the output of another task; (iii) studies of object-existence hallucination, because existence judgements are the K = 0 case of selectivity. Works that fail admission are not coded on facets A–H.

---

## Facet G — Reliability condition evaluated or addressed (multi-label; `nominal` if none)
Code a condition only if the work **evaluates** it on a dedicated split, protocol or perturbation, **or** proposes a mechanism explicitly designed for it. A mention in the discussion is not enough. Standard benchmarks whose design contains the condition count when they are evaluated (gRefCOCO, MeViS and AVSBench MS3 contain multi-target queries; gRefCOCO, Multi3DRefer, Ref-AVS Null and HumanRef contain no-target queries). Each condition corresponds to a transformation of (X, q) (survey Table "conditions").

| Value | Definition | Decision rules |
|---|---|---|
| `nominal` | No condition beyond the standard i.i.d. benchmark. | |
| `missing modality` | A modality of X or q is absent at test (or training) time. | Includes muted audio, dropped depth, missing subtitles, and blind or unimodal baselines reported as tests of modality reliance. A task designed without a modality (depth-free 3D grounding) is not a missing-modality test. |
| `degraded/noisy modality` | An input modality is corrupted (noise, blur, compression, weather, sensor noise). | Annotation (label) noise is **not** this value; code label-noise audits as `analysis` with the relevant other G values. |
| `conflicting modalities` | Modalities carry incongruent evidence (mismatched audio, misleading text, swapped streams). | |
| `ambiguity/distractors` | Several plausible candidates; same-category distractors; ambiguous or underspecified queries; hard negatives. | |
| `absent target/false premise` | Queries whose referent does not exist (K = 0). | |
| `multi-target` | Queries with K > 1 referents. | |
| `domain/sensor shift` | Train/test distribution shift: cross-dataset, new domain, new sensor or viewpoint. | Includes zero-shot evaluation on a dataset not used for training and unseen query templates. |
| `novel categories/compositions` | Unseen categories, attributes or compositions at test time; open-vocabulary transfer. | |
| `adversarial` | Worst-case perturbations, adversarial queries or backdoors. | |
| `long-horizon drift` | Long videos or sequences where context is long or errors accumulate. | Includes multi-round conversational grounding evaluated per round. |

## Facet H — Verification mechanism in the method (multi-label; `none` if none)

| Value | Definition |
|---|---|
| `none` | No mechanism that checks or qualifies the output. |
| `existence/abstention head` | An explicit output for "no referent" or abstention (token, classifier, trained threshold), including a trained correspondence score used to decide whether the queried source is present. A fixed threshold applied only at evaluation is not coded. |
| `calibrated confidence` | Confidence or uncertainty estimates designed to reflect correctness (uncertainty modelling, calibration, conformal sets). A plain detection score is not enough. |
| `cycle/REG consistency` | Regenerating or re-describing the predicted region and checking it against the query (speaker–listener). |
| `temporal/cross-view consistency` | Agreement across frames or views used to check or filter outputs. Mechanisms that only enforce consistency during training or prediction (memory attention, multi-view fusion) are not verification. |
| `self-verification/re-grounding` | The model re-examines its own output (zoom-in, critique, re-ground) before answering. |
| `external verifier` | A separate model scores or validates the output. |
| `traceable evidence` | The output exposes checkable intermediate evidence (cited boxes, timestamps, reasoning steps tied to regions). |
| `interactive clarification` | The system asks the user to resolve ambiguity. |

---
