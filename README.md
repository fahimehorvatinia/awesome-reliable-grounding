<div align="center">

# 🎯 Awesome Reliable Multimodal Grounding

**A curated guide to grounding methods, benchmarks and reliability evidence.**

![papers](https://img.shields.io/badge/papers-373-blue) ![surveys](https://img.shields.io/badge/surveys-41-blueviolet) ![benchmark values](https://img.shields.io/badge/benchmark%20values-1109-orange) ![license](https://img.shields.io/badge/license-CC%20BY%204.0-lightgrey)

</div>

A grounding system can locate a person described in a sentence, mark the object making a sound or find the moment an event occurs in a video. What happens when the sound is missing, two cues disagree or the requested person never appears? Browse the evidence by [condition](#reliability-conditions), [output check](#verification-mechanisms) or [benchmark](#benchmarks).

Companion repository for *Reliable Multimodal Grounding: A Survey* by Fahimeh Orvati Nia.

## 📌 At a glance

| Collection | Coverage |
|---|---|
| Primary records | **373** · 316 peer-reviewed · 48 preprints ⚠️ · 9 workshop papers (W) |
| Roles | **274 methods** · 44 datasets or benchmarks · 45 analyses or audits · 10 supporting works |
| Additional reading | **41 surveys** outside the primary records |
| Code or project links | **202** records |
| Benchmark index | **85** curated entries |
| Extracted results | **1,109** values from 208 works |
| Methods with no recorded check or evidence mechanism in facet H | **213 of 274** (77.7%) |

The primary search closed on **17 November 2026**. The [original release](https://github.com/fahimehorvatinia/awesome-reliable-grounding/tree/2ba9baef0a0e1e3f23e0556ec4ceeab038b63eff) counted 284 methods. The [current codebook](data/codebook.md) keeps the same 373 records and places 10 contextual works in a separate supporting role. [Publication metadata](data/corrections/revision_changes.jsonl) reflects subsequent corrections. [Supplementary searches](search/) are separate from these counts.

## 🗂️ Contents

| Browse papers | Reliability | Resources |
|---|---|---|
| [🖼️ Image](#image) | [Reliability conditions](#reliability-conditions) | [Surveys](#surveys) |
| [🎬 Video](#video) | [Checks and evidence](#verification-mechanisms) | [Taxonomy](#taxonomy) |
| [🔊 Audio and audio-visual](#audio-and-audio-visual) | [Benchmarks](#benchmarks) | [Data and scripts](#data-and-scripts) |
| [🧊 3D and spatial](#3d-and-spatial) | [Diagnostic](diagnostic/) | [Citation](#citation) |
| [🛰️ Other sensors and domains](#other-sensors-and-domains) |  | [Search records](search/) |
| [📎 Cross-cutting analyses](#cross-cutting-analyses) |  |  |

<a id="taxonomy"></a>

## 🧭 Taxonomy

Each record has one role or method type in facet E. The other facets allow multiple labels. The [codebook](data/codebook.md) defines admission rules, borderline cases and each label.

| Facet | Question | Examples |
|---|---|---|
| **A** Query | How is the referent specified? | Expression, speech, sound, exemplar, gesture |
| **B** Target | Where is the referent sought? | Image, video, audio, point cloud, RGB-D, medical image |
| **C** Referent | What is sought? | Object, part, region, set, event, sound source |
| **D** Output | What location is returned? | Point, box, mask, interval, track, indexed text |
| **E** Method or role | What does the work contribute? | E1–E9 method, dataset, analysis, supporting work |
| **F** Supervision | How is the system trained? | Full, weak, self-supervised, synthetic, reward-based |
| **G** Condition | What challenge does the work address? | Missing input, ambiguity, absence, shift, drift |
| **H** Checks and evidence | What supports or checks the prediction? | Abstention, uncertainty, consistency, evidence, clarification |

For browsing, each work appears once below. A work covering several families is listed under the first match in this order — 3D, audio, other sensors, video, image. Analyses without a target modality appear separately. The [method-family counts](data/method_families.csv) allow overlap.

<a id="image"></a>

## 🖼️ Image

**144 records** · 94 methods · 16 datasets and benchmarks · 29 analyses and audits · 5 supporting works

<details open><summary><b>Datasets and benchmarks</b> (16)</summary>

| Paper | Venue | Code or project |
|---|---|---|
| [Exposing and Evaluating Hallucinations for GUI Grounding](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Exposing_and_Evaluating_Hallucinations_for_GUI_Grounding_CVPR_2026_paper.html) | CVPR 2026 | — |
| [Grounded Chain-of-Thought for Multimodal Large Language Models](https://openaccess.thecvf.com/content/CVPR2026/html/Wu_Grounded_Chain-of-Thought_for_Multimodal_Large_Language_Models_CVPR_2026_paper.html) | CVPR 2026 | — |
| [When Seeing Is Not Enough: Benchmarking Interactive Visual Grounding in LVLMs](https://doi.org/10.18653/2026.emnlp-main.488) | EMNLP 2026 | — |
| [Counterfactual Segmentation Reasoning: Diagnosing and Mitigating Pixel-Grounding Hallucination](https://arxiv.org/abs/2506.21546) | arXiv ⚠️ | [code](https://github.com/plan-lab/HalluSegBench) |
| [Revisiting Referring Expression Comprehension Evaluation in the Era of Large Multimodal Models](https://doi.org/10.1109/CVPRW67362.2025.00056) | CVPR 2025 Workshops (BEAM) (W) | [code](https://github.com/JierunChen/Ref-L4) |
| [HallusionBench: An Advanced Diagnostic Suite for Entangled Language Hallucination and Visual Illusion in Large Vision-Language Models](https://doi.org/10.1109/CVPR52733.2024.01363) | CVPR 2024 | — |
| [Unveiling Typographic Deceptions: Insights of the Typographic Vulnerability in Large Vision-Language Models](https://doi.org/10.1007/978-3-031-73202-7_11) | ECCV 2024 | — |
| [Described Object Detection: Liberating Object Detection with Flexible Expressions](https://proceedings.neurips.cc/paper_files/paper/2023/hash/f9fd24fd32eccc14cd3ecd3716a1cbf8-Abstract-Conference.html) | NeurIPS 2023 | [code](https://github.com/shikras/d-cube) |
| [Evaluating Object Hallucination in Large Vision-Language Models](https://doi.org/10.18653/v1/2023.emnlp-main.20) | EMNLP 2023 | [code](https://github.com/RUCAIBox/POPE) |
| [GREC: Generalized Referring Expression Comprehension](https://arxiv.org/abs/2308.16182) | arXiv ⚠️ | [code](https://github.com/henghuiding/gRefCOCO) |
| [GRIT: General Robust Image Task Benchmark](https://arxiv.org/abs/2204.13653) | arXiv ⚠️ | — |
| [Cops-Ref: A New Dataset and Task on Compositional Referring Expression Comprehension](https://doi.org/10.1109/CVPR42600.2020.01010) | CVPR 2020 | — |
| [CLEVR-Ref+: Diagnosing Visual Reasoning With Referring Expressions](https://doi.org/10.1109/CVPR.2019.00431) | CVPR 2019 | — |
| [Talk2Car: Taking Control of Your Self-Driving Car](https://doi.org/10.18653/v1/d19-1215) | EMNLP-IJCNLP 2019 | — |
| [Flickr30k Entities: Collecting Region-to-Phrase Correspondences for Richer Image-to-Sentence Models](https://doi.org/10.1007/s11263-016-0965-7) | IJCV 2017 (vol. 123(1):74-93); conference version ICCV 2015 | — |
| [ReferItGame: Referring to Objects in Photographs of Natural Scenes](https://doi.org/10.3115/v1/D14-1086) | EMNLP 2014 | — |

</details>

<details><summary><b>Methods</b> (94)</summary>

| Paper | Venue | Type | Code or project |
|---|---|---|---|
| [Angular Supervision for Visual Object Grounding in Autoregressive Vision-Language Models](https://arxiv.org/abs/2610.32220) | arXiv ⚠️ | E9 · Training-free composition | — |
| [CLUE: Crossmodal disambiguation via Language-vision Understanding with attEntion](https://arxiv.org/abs/2602.08999) | arXiv ⚠️ | E6 · Coordinates as text | — |
| [DeepEyes: Incentivizing "Thinking with Images" via Reinforcement Learning](https://proceedings.iclr.cc/paper_files/paper/2026/hash/cdb347d7516d52a9280ea9d6708911f6-Abstract-Conference.html) | ICLR 2026 | E8 · Agentic or RL reasoning | [code](https://github.com/Visual-Agent/DeepEyes) |
| [IAG: Input-aware Backdoor Attack on VLM-based Visual Grounding](https://openaccess.thecvf.com/content/CVPR2026/html/Li_IAG_Input-aware_Backdoor_Attack_on_VLM-based_Visual_Grounding_CVPR_2026_paper.html) | CVPR 2026 | E6 · Coordinates as text | — |
| [MVGGT: Multimodal Visual Geometry Grounded Transformer for Multiview 3D Referring Expression Segmentation](https://openaccess.thecvf.com/content/CVPR2026/html/Wu_MVGGT_Multimodal_Visual_Geometry_Grounded_Transformer_for_Multiview_3D_Referring_CVPR_2026_paper.html) | CVPR 2026 | E2 · Dense fusion | [code](https://mvggt.github.io/) |
| [PROVE: Probabilistic Visual Grounding via Patch-Level Evidence for Vision-Language Models](https://arxiv.org/abs/2610.32440) | arXiv ⚠️ | E4 · Open-set pretraining | — |
| [Rex-Thinker: Grounded Object Referring via Chain-of-Thought Reasoning](https://iclr.cc/virtual/2026/poster/10008562) | ICLR 2026 | E8 · Agentic or RL reasoning | [code](https://github.com/IDEA-Research/Rex-Thinker) |
| [SafeGround: Know When to Trust GUI Grounding Models via Uncertainty Calibration](https://arxiv.org/abs/2602.02419) | ICLR 2026 Workshop (Agentic AI in the Wild); ICML 2026 Workshop (Trustworthy AI for Good) (W) | E6 · Coordinates as text | — |
| [SegCompass: Exploring Interpretable Alignment with Sparse Autoencoders for Enhanced Reasoning Segmentation](https://openaccess.thecvf.com/content/CVPR2026/html/Lu_SegCompass_Exploring_Interpretable_Alignment_with_Sparse_Autoencoders_for_Enhanced_Reasoning_CVPR_2026_paper.html) | CVPR 2026 | E8 · Agentic or RL reasoning | [code](https://github.com/ZhenyuLU-Heliodore/SegCompass) |
| [Surrogate Uncertainty for Black-box Visual Grounding](https://arxiv.org/abs/2610.39798) | arXiv ⚠️ | E9 · Training-free composition | — |
| [Teaching MLLMs to Say No: Generalized Referring Expression Comprehension via Refusal Calibrated GRPO](https://arxiv.org/abs/2608.04698) | arXiv ⚠️ | E8 · Agentic or RL reasoning | — |
| [Traceable Evidence Enhanced Visual Grounded Reasoning: Evaluation and Method](https://proceedings.iclr.cc/paper_files/paper/2026/hash/f09ab24aa37ae2664b3d923cdb0319b5-Abstract-Conference.html) | ICLR 2026 | E8 · Agentic or RL reasoning | [code](https://github.com/Haochen-Wang409/TreeVGR) |
| [VIRO: Robust and Efficient Neuro-Symbolic Reasoning with Verification for Referring Expression Comprehension](https://openaccess.thecvf.com/content/CVPR2026/html/Park_VIRO_Robust_and_Efficient_Neuro-Symbolic_Reasoning_with_Verification_for_Referring_CVPR_2026_paper.html) | CVPR 2026 | E9 · Training-free composition | — |
| [Zoom Consistency: A Free Confidence Signal in Multi-Step Visual Grounding Pipelines](https://arxiv.org/abs/2604.15376) | arXiv ⚠️ | E9 · Training-free composition | [code](https://github.com/omxyz/zoom-consistency-routing) |
| [Advancing Visual Large Language Model for Multi-granular Versatile Perception](https://openaccess.thecvf.com/content/ICCV2025/html/Xiang_Advancing_Visual_Large_Language_Model_for_Multi-granular_Versatile_Perception_ICCV_2025_paper.html) | ICCV 2025 | E3 · Query-based set prediction | [code](https://github.com/xiangwentao666/MVP-LM) |
| [DeRIS: Decoupling Perception and Cognition for Enhanced Referring Image Segmentation through Loopback Synergy](https://doi.org/10.1109/ICCV51701.2025.01854) | ICCV 2025 | E3 · Query-based set prediction | [code](https://github.com/Dmmm1997/DeRIS) |
| [Detect Anything via Next Point Prediction](https://arxiv.org/abs/2510.12798) | arXiv ⚠️ | E8 · Agentic or RL reasoning | [code](https://github.com/IDEA-Research/Rex-Omni) |
| [Enhancing Trustworthy GUI Grounding via Self-Critiqued Reinforcement Learning](https://arxiv.org/abs/2510.27266) | arXiv ⚠️ | E8 · Agentic or RL reasoning | — |
| [Hierarchical Alignment-enhanced Adaptive Grounding Network for Generalized Referring Expression Comprehension](https://doi.org/10.1609/aaai.v39i8.32867) | AAAI 2025 | E3 · Query-based set prediction | — |
| [MLLMs Know Where to Look: Training-free Perception of Small Visual Details with Multimodal LLMs](https://proceedings.iclr.cc/paper_files/paper/2025/hash/aaa0ac4253da75faf9b0dc0dda062612-Abstract-Conference.html) | ICLR 2025 | E9 · Training-free composition | [code](https://github.com/saccharomycetes/mllms_know) |
| [POPEN: Preference-Based Optimization and Ensemble for LVLM-Based Reasoning Segmentation](https://openaccess.thecvf.com/content/CVPR2025/html/Zhu_POPEN_Preference-Based_Optimization_and_Ensemble_for_LVLM-Based_Reasoning_Segmentation_CVPR_2025_paper.html) | CVPR 2025 | E7 · Mask token | — |
| [Reasoning to Attend: Try to Understand How &lt;SEG&gt; Token Works](https://openaccess.thecvf.com/content/CVPR2025/html/Qian_Reasoning_to_Attend_Try_to_Understand_How_SEG_Token_Works_CVPR_2025_paper.html) | CVPR 2025 | E7 · Mask token | [code](https://github.com/rui-qian/READ) |
| [Seg-Zero: Reasoning-Chain Guided Segmentation via Cognitive Reinforcement](https://arxiv.org/abs/2503.06520) | arXiv ⚠️ | E8 · Agentic or RL reasoning | [code](https://github.com/JIA-Lab-research/Seg-Zero) |
| [SegLLM: Multi-round Reasoning Segmentation with Large Language Models](https://proceedings.iclr.cc/paper_files/paper/2025/hash/8e125fb53198f2143716d969584d0a28-Abstract-Conference.html) | ICLR 2025 | E7 · Mask token | [project](https://berkeley-hipie.github.io/segllm.github.io/) |
| [Text4Seg: Reimagining Image Segmentation as Text Generation](https://proceedings.iclr.cc/paper_files/paper/2025/hash/04d8c25cbf0d5e1b70d64e672ac92637-Abstract-Conference.html) | ICLR 2025 | E6 · Coordinates as text | [code](https://github.com/mc-lan/Text4Seg) |
| [Visual-RFT: Visual Reinforcement Fine-Tuning](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_Visual-RFT_Visual_Reinforcement_Fine-Tuning_ICCV_2025_paper.html) | ICCV 2025 | E8 · Agentic or RL reasoning | [code](https://github.com/Liuziyu77/Visual-RFT) |
| [VLM-R1: A Stable and Generalizable R1-style Large Vision-Language Model](https://arxiv.org/abs/2504.07615) | arXiv ⚠️ | E8 · Agentic or RL reasoning | [code](https://github.com/om-ai-lab/VLM-R1) |
| [Your Large Vision-Language Model Only Needs A Few Attention Heads For Visual Grounding](https://doi.org/10.1109/CVPR52734.2025.00872) | CVPR 2025 | E9 · Training-free composition | [code](https://github.com/seilk/LocalizationHeads) |
| [Zero-Shot Referring Expression Comprehension via Vison-Language True/False Verification](https://arxiv.org/abs/2509.09958) | arXiv ⚠️ | E9 · Training-free composition | — |
| [Adversarial Robustness for Visual Grounding of Multimodal Large Language Models](https://arxiv.org/abs/2405.09981) | ICLR 2024 Workshop on Reliable and Responsible Foundation Models (arXiv) (W) | E6 · Coordinates as text | — |
| [CLIP-VG: Self-paced Curriculum Adapting of CLIP for Visual Grounding](https://doi.org/10.1109/TMM.2023.3321501) | IEEE TMM 2024 (vol. 26, pp. 4334-4347) | E2 · Dense fusion | [code](https://github.com/linhuixiao/CLIP-VG) |
| [CogVLM: Visual Expert for Pretrained Language Models](https://doi.org/10.52202/079017-3860) | NeurIPS 2024 | E6 · Coordinates as text | [code](https://github.com/THUDM/CogVLM) |
| [Curriculum Point Prompting for Weakly-Supervised Referring Image Segmentation](https://doi.org/10.1109/CVPR52733.2024.01301) | CVPR 2024 | E5 · Promptable segmenter and adapter | — |
| [Emergent Visual Grounding in Large Multimodal Models Without Grounding Supervision](https://arxiv.org/abs/2410.08209) | arXiv ⚠️ | E9 · Training-free composition | — |
| [Ferret-v2: An Improved Baseline for Referring and Grounding with Large Language Models](https://openreview.net/forum?id=EEPBOB2Xww) | COLM 2024 | E6 · Coordinates as text | — |
| [Ferret: Refer and Ground Anything Anywhere at Any Granularity](https://proceedings.iclr.cc/paper_files/paper/2024/hash/fd6613131889a4b656206c50a8bd7790-Abstract-Conference.html) | ICLR 2024 | E6 · Coordinates as text | [code](https://github.com/apple/ml-ferret) |
| [Florence-2: Advancing a Unified Representation for a Variety of Vision Tasks](https://doi.org/10.1109/CVPR52733.2024.00461) | CVPR 2024 | E6 · Coordinates as text | — |
| [Generating Enhanced Negatives for Training Language-Based Object Detectors](https://doi.org/10.1109/CVPR52733.2024.01290) | CVPR 2024 | E4 · Open-set pretraining | [code](https://github.com/xiaofeng94/Gen-Enhanced-Negs) |
| [GLaMM: Pixel Grounding Large Multimodal Model](https://doi.org/10.1109/CVPR52733.2024.01236) | CVPR 2024 | E7 · Mask token | [code](https://github.com/mbzuai-oryx/groundingLMM) |
| [Groma: Localized Visual Tokenization for Grounding Multimodal Large Language Models](https://doi.org/10.1007/978-3-031-72658-3_24) | ECCV 2024 | E1 · Proposal and ranking | [project](https://groma-mllm.github.io/) |
| [GROUNDHOG: Grounding Large Language Models to Holistic Segmentation](https://openaccess.thecvf.com/content/CVPR2024/html/Zhang_GROUNDHOG_Grounding_Large_Language_Models_to_Holistic_Segmentation_CVPR_2024_paper.html) | CVPR 2024 | E7 · Mask token | [project](https://groundhog-mllm.github.io/) |
| [Grounding DINO: Marrying DINO with Grounded Pre-training for Open-Set Object Detection](https://doi.org/10.1007/978-3-031-72970-6_3) | ECCV 2024 | E4 · Open-set pretraining | [code](https://github.com/IDEA-Research/GroundingDINO) |
| [Grounding Multimodal Large Language Models to the World](https://proceedings.iclr.cc/paper_files/paper/2024/hash/e112a4671e8779aa9f640a0e3f81bd26-Abstract-Conference.html) | ICLR 2024 | E6 · Coordinates as text | [code](https://aka.ms/kosmos-2) |
| [GSVA: Generalized Segmentation via Multimodal Large Language Models](https://doi.org/10.1109/CVPR52733.2024.00370) | CVPR 2024 | E7 · Mask token | [code](https://github.com/LeapLabTHU/GSVA) |
| [LISA: Reasoning Segmentation via Large Language Model](https://doi.org/10.1109/CVPR52733.2024.00915) | CVPR 2024 | E7 · Mask token | [code](https://github.com/dvlab-research/LISA) |
| [Mask Grounding for Referring Image Segmentation](https://doi.org/10.1109/CVPR52733.2024.02509) | CVPR 2024 | E2 · Dense fusion | — |
| [Mono3DVG: 3D Visual Grounding in Monocular Images](https://doi.org/10.1609/aaai.v38i7.28525) | AAAI 2024 | E3 · Query-based set prediction | [code](https://github.com/ZhanYang-nwpu/Mono3DVG) |
| [OMG-LLaVA: Bridging Image-level, Object-level, Pixel-level Reasoning and Understanding](https://doi.org/10.52202/079017-2291) | NeurIPS 2024 | E7 · Mask token | [project](https://lxtgh.github.io/project/omg_llava/) |
| [OneRef: Unified One-tower Expression Grounding and Segmentation with Mask Referring Modeling](https://proceedings.neurips.cc/paper_files/paper/2024/hash/fcd812a51b8f8d05cfea22e3c9c4b369-Abstract-Conference.html) | NeurIPS 2024 | E2 · Dense fusion | [code](https://github.com/linhuixiao/OneRef) |
| [PixelLM: Pixel Reasoning with Large Multimodal Model](https://doi.org/10.1109/CVPR52733.2024.02491) | CVPR 2024 | E7 · Mask token | [project](https://pixellm.github.io/) |
| [PSALM: Pixelwise SegmentAtion with Large Multi-modal Model](https://doi.org/10.1007/978-3-031-72754-2_5) | ECCV 2024 | E3 · Query-based set prediction | — |
| [SAM4MLLM: Enhance Multi-Modal Large Language Model for Referring Expression Segmentation](https://doi.org/10.1007/978-3-031-73004-7_19) | ECCV 2024 | E5 · Promptable segmenter and adapter | [code](https://github.com/AI-Application-and-Integration-Lab/SAM4MLLM) |
| [See Say and Segment: Teaching LMMs to Overcome False Premises](https://openaccess.thecvf.com/content/CVPR2024/html/Wu_See_Say_and_Segment_Teaching_LMMs_to_Overcome_False_Premises_CVPR_2024_paper.html) | CVPR 2024 | E7 · Mask token | [code](https://github.com/see-say-segment/sesame) |
| [SimVG: A Simple Framework for Visual Grounding with Decoupled Multi-modal Fusion](https://proceedings.neurips.cc/paper_files/paper/2024/hash/dc6319dde4fb182b22fb902da9418566-Abstract-Conference.html) | NeurIPS 2024 | E2 · Dense fusion | [code](https://github.com/Dmmm1997/SimVG) |
| [T-Rex2: Towards Generic Object Detection via Text-Visual Prompt Synergy](https://doi.org/10.1007/978-3-031-73414-4_3) | ECCV 2024 | E4 · Open-set pretraining | [code](https://github.com/IDEA-Research/T-Rex) |
| [Talk2BEV: Language-enhanced Bird’s-eye View Maps for Autonomous Driving](https://doi.org/10.1109/icra57147.2024.10611485) | ICRA 2024 | E9 · Training-free composition | — |
| [Unveiling Parts Beyond Objects: Towards Finer-Granularity Referring Expression Segmentation](https://doi.org/10.1109/CVPR52733.2024.01235) | CVPR 2024 | E3 · Query-based set prediction | [code](https://github.com/Rubics-Xuan/MRES) |
| [V\*: Guided Visual Search as a Core Mechanism in Multimodal LLMs](https://openaccess.thecvf.com/content/CVPR2024/html/Wu_V_Guided_Visual_Search_as_a_Core_Mechanism_in_Multimodal_CVPR_2024_paper.html) | CVPR 2024 | E8 · Agentic or RL reasoning | [code](https://github.com/penghao-wu/vstar) |
| [VisionLLM v2: An End-to-End Generalist Multimodal Large Language Model for Hundreds of Vision-Language Tasks](https://doi.org/10.52202/079017-2235) | NeurIPS 2024 | E7 · Mask token | — |
| [Visual CoT: Advancing Multi-Modal Language Models with a Comprehensive Dataset and Benchmark for Chain-of-Thought Reasoning](https://proceedings.neurips.cc/paper_files/paper/2024/hash/0ff38d72a2e0aa6dbe42de83a17b2223-Abstract-Datasets_and_Benchmarks_Track.html) | NeurIPS 2024 Datasets and Benchmarks | E6 · Coordinates as text | [code](https://github.com/deepcs233/Visual-CoT) |
| [Beyond One-to-One: Rethinking the Referring Image Segmentation](https://doi.org/10.1109/ICCV51070.2023.00376) | ICCV 2023 | E2 · Dense fusion | [code](https://github.com/toggle1995/RIS-DMMI) |
| [Contrastive Grouping with Transformer for Referring Image Segmentation](https://doi.org/10.1109/CVPR52729.2023.02257) | CVPR 2023 | E3 · Query-based set prediction | [code](https://github.com/Toneyaya/CGFormer) |
| [Generalized Decoding for Pixel, Image, and Language](https://doi.org/10.1109/CVPR52729.2023.01451) | CVPR 2023 | E3 · Query-based set prediction | — |
| [GRES: Generalized Referring Expression Segmentation](https://doi.org/10.1109/CVPR52729.2023.02259) | CVPR 2023 | E3 · Query-based set prediction | [code](https://henghuiding.github.io/GRES) |
| [Language Adaptive Weight Generation for Multi-task Visual Grounding](https://doi.org/10.1109/CVPR52729.2023.01045) | CVPR 2023 | E2 · Dense fusion | — |
| [LISA++: An Improved Baseline for Reasoning Segmentation with Large Language Model](https://arxiv.org/abs/2312.17240) | arXiv ⚠️ | E7 · Mask token | — |
| [MiniGPT-v2: large language model as a unified interface for vision-language multi-task learning](https://arxiv.org/abs/2310.09478) | arXiv ⚠️ | E6 · Coordinates as text | [project](https://minigpt-v2.github.io) |
| [Qwen-VL: A Versatile Vision-Language Model for Understanding, Localization, Text Reading, and Beyond](https://arxiv.org/abs/2308.12966) | arXiv ⚠️ | E6 · Coordinates as text | [code](https://github.com/QwenLM/Qwen-VL) |
| [Referring Image Segmentation Using Text Supervision](https://doi.org/10.1109/ICCV51070.2023.02022) | ICCV 2023 | E2 · Dense fusion | [code](https://github.com/fawnliu/TRIS) |
| [Segment Everything Everywhere All at Once](https://proceedings.neurips.cc/paper_files/paper/2023/hash/3ef61f7e4afacf9a2c5b71c726172b86-Abstract-Conference.html) | NeurIPS 2023 | E5 · Promptable segmenter and adapter | — |
| [Shikra: Unleashing Multimodal LLM's Referential Dialogue Magic](https://arxiv.org/abs/2306.15195) | arXiv ⚠️ | E6 · Coordinates as text | [code](https://github.com/shikras/shikra) |
| [TransVG++: End-to-End Visual Grounding With Language Conditioned Vision Transformer](https://doi.org/10.1109/TPAMI.2023.3296823) | IEEE TPAMI 2023 (vol. 45) | E2 · Dense fusion | [code](https://github.com/djiajunustc/TransVG) |
| [Zero-shot Referring Image Segmentation with Global-Local Context Features](https://doi.org/10.1109/CVPR52729.2023.01864) | CVPR 2023 | E9 · Training-free composition | [code](https://github.com/Seonghoon-Yu/Zero-shot-RIS) |
| [CRIS: CLIP-Driven Referring Image Segmentation](https://doi.org/10.1109/CVPR52688.2022.01139) | CVPR 2022 | E2 · Dense fusion | — |
| [Grounded Language-Image Pre-training](https://doi.org/10.1109/CVPR52688.2022.01069) | CVPR 2022 | E4 · Open-set pretraining | [code](https://github.com/microsoft/GLIP) |
| [LAVT: Language-Aware Vision Transformer for Referring Image Segmentation](https://doi.org/10.1109/CVPR52688.2022.01762) | CVPR 2022 | E2 · Dense fusion | [code](https://github.com/yz93/LAVT-RIS) |
| [OFA: Unifying Architectures, Tasks, and Modalities Through a Simple Sequence-to-Sequence Learning Framework](https://proceedings.mlr.press/v162/wang22al.html) | ICML 2022 (PMLR 162) | E6 · Coordinates as text | [code](https://github.com/OFA-Sys/OFA) |
| [Pseudo-Q: Generating Pseudo Language Queries for Visual Grounding](https://doi.org/10.1109/CVPR52688.2022.01507) | CVPR 2022 | E2 · Dense fusion | [code](https://github.com/LeapLabTHU/Pseudo-Q) |
| [ReCLIP: A Strong Zero-Shot Baseline for Referring Expression Comprehension](https://doi.org/10.18653/v1/2022.acl-long.357) | ACL 2022 | E9 · Training-free composition | [code](https://www.github.com/allenai/reclip) |
| [ReSTR: Convolution-free Referring Image Segmentation Using Transformers](https://doi.org/10.1109/CVPR52688.2022.01761) | CVPR 2022 | E2 · Dense fusion | — |
| [SeqTR: A Simple yet Universal Network for Visual Grounding](https://doi.org/10.1007/978-3-031-19833-5_35) | ECCV 2022 | E2 · Dense fusion | [code](https://github.com/sean-zhuh/SeqTR) |
| [Giving Commands to a Self-Driving Car: How to Deal with Uncertain Situations?](https://doi.org/10.1016/j.engappai.2021.104257) | Engineering Applications of Artificial Intelligence 2021 | E1 · Proposal and ranking | — |
| [Locate then Segment: A Strong Pipeline for Referring Image Segmentation](https://doi.org/10.1109/CVPR46437.2021.00973) | CVPR 2021 | E2 · Dense fusion | — |
| [MDETR - Modulated Detection for End-to-End Multi-Modal Understanding](https://doi.org/10.1109/ICCV48922.2021.00180) | ICCV 2021 | E4 · Open-set pretraining | [code](https://github.com/ashkamath/mdetr) |
| [Referring Transformer: A One-step Approach to Multi-task Visual Grounding](https://proceedings.neurips.cc/paper_files/paper/2021/hash/a376802c0811f1b9088828288eb0d3f0-Abstract.html) | NeurIPS 2021 | E3 · Query-based set prediction | — |
| [TransVG: End-to-End Visual Grounding with Transformers](https://doi.org/10.1109/ICCV48922.2021.00179) | ICCV 2021 | E2 · Dense fusion | [code](https://github.com/djiajunustc/TransVG) |
| [Vision-Language Transformer and Query Generation for Referring Segmentation](https://doi.org/10.1109/ICCV48922.2021.01601) | ICCV 2021 | E3 · Query-based set prediction | [code](https://github.com/henghuiding/Vision-Language-Transformer) |
| [Graph-Structured Referring Expression Reasoning in the Wild](https://doi.org/10.1109/CVPR42600.2020.00997) | CVPR 2020 | E1 · Proposal and ranking | [code](https://github.com/sibeiyang/sgmn) |
| [Multi-task Collaborative Network for Joint Referring Expression Comprehension and Segmentation](https://doi.org/10.1109/CVPR42600.2020.01005) | CVPR 2020 | E2 · Dense fusion | [code](https://github.com/luogen1996/MCN) |
| [Zero-Shot Grounding of Objects from Natural Language Queries](https://doi.org/10.1109/ICCV.2019.00479) | ICCV 2019 | E2 · Dense fusion | [code](https://github.com/TheShadow29/zsgnet-pytorch) |
| [MAttNet: Modular Attention Network for Referring Expression Comprehension](https://doi.org/10.1109/CVPR.2018.00142) | CVPR 2018 | E1 · Proposal and ranking | [code](https://github.com/lichengunc/MAttNet) |
| [Generation and Comprehension of Unambiguous Object Descriptions](https://doi.org/10.1109/CVPR.2016.9) | CVPR 2016 | E1 · Proposal and ranking | [code](https://github.com/mjhucla/Google_Refexp_toolbox) |
| [Modeling Context in Referring Expressions](https://doi.org/10.1007/978-3-319-46475-6_5) | ECCV 2016 | E1 · Proposal and ranking | [code](https://github.com/lichengunc/refer) |
| [Segmentation from Natural Language Expressions](https://doi.org/10.1007/978-3-319-46448-0_7) | ECCV 2016 | E2 · Dense fusion | — |

</details>

<details><summary><b>Analyses and audits</b> (29)</summary>

| Paper | Venue | Code or project |
|---|---|---|
| [Confidence Scores in Open-Vocabulary Detection Are a Biased Mixture of Scale and Semantics](https://arxiv.org/abs/2607.10993) | arXiv ⚠️ | — |
| [From Drop-off to Recovery: A Mechanistic Analysis of Segmentation in MLLMs](https://arxiv.org/abs/2603.17228) | arXiv ⚠️ | — |
| [Grounding Isn't Knowing: Do VLMs Need Object Localization for Spatial Reasoning?](https://arxiv.org/abs/2608.23074) | arXiv ⚠️ | — |
| [Mechanisms of Object Localization in Vision-Language Models](https://openaccess.thecvf.com/content/CVPR2026/html/Schaumloffel_Mechanisms_of_Object_Localization_in_Vision-Language_Models_CVPR_2026_paper.html) | CVPR 2026 | — |
| [On Robustness and Chain-of-Thought Consistency of RL-Finetuned VLMs](https://proceedings.mlr.press/v306/zhao26am.html) | ICML 2026 (PMLR 306) | — |
| [Retrieval Heads Meet Vision: Uncovering How VLMs Locate and Extract Visual Information](https://arxiv.org/abs/2608.27417) | arXiv ⚠️ | — |
| [Cross-modal Information Flow in Multimodal Large Language Models](https://doi.org/10.1109/CVPR52734.2025.01842) | CVPR 2025 | [code](https://github.com/FightingFighting/cross-modal-information-flow-in-MLLM) |
| [Interpreting and Editing Vision-Language Representations to Mitigate Hallucinations](https://proceedings.iclr.cc/paper_files/paper/2025/hash/9f14fb9acd243c13c95d4a490d1684ce-Abstract-Conference.html) | ICLR 2025 | [code](https://github.com/nickjiang2378/vlm-hallucinations) |
| [Same Task, Different Circuits: Disentangling Modality-Specific Mechanisms in VLMs](https://doi.org/10.52202/085713-2228) | NeurIPS 2025 | — |
| [Sparse Autoencoders Learn Monosemantic Features in Vision-Language Models](https://doi.org/10.52202/085713-3202) | NeurIPS 2025 | [code](https://github.com/ExplainableML/sae-for-vlm) |
| [Towards Interpreting Visual Information Processing in Vision-Language Models](https://proceedings.iclr.cc/paper_files/paper/2025/hash/900fb3439e4968df79a6f2bfedec49cd-Abstract-Conference.html) | ICLR 2025 | [code](https://github.com/clemneo/llava-interp) |
| [What Do VLMs NOTICE? A Mechanistic Interpretability Pipeline for Gaussian-Noise-free Text-Image Corruption and Evaluation](https://doi.org/10.18653/v1/2025.naacl-long.571) | NAACL 2025 | — |
| [What's in the Image? A Deep-Dive into the Vision of Vision Language Models](https://openaccess.thecvf.com/content/CVPR2025/html/Kaduri_Whats_in_the_Image_A_Deep-Dive_into_the_Vision_of_CVPR_2025_paper.html) | CVPR 2025 | — |
| [Words or Vision: Do Vision-Language Models Have Blind Faith in Text?](https://doi.org/10.1109/CVPR52734.2025.00366) | CVPR 2025 | — |
| [Interpreting CLIP's Image Representation via Text-Based Decomposition](https://proceedings.iclr.cc/paper_files/paper/2024/hash/5085a2b8c298edeadc46b9ffe6df5f64-Abstract-Conference.html) | ICLR 2024 | [code](https://github.com/yossigandelsman/clip_text_span) |
| [Understanding Information Storage and Transfer in Multi-Modal Large Language Models](https://proceedings.neurips.cc/paper_files/paper/2024/hash/0dfe31d6e703e138d46a7d2fced38b7c-Abstract-Conference.html) | NeurIPS 2024 | — |
| [MM-SHAP: A Performance-agnostic Metric for Measuring Multimodal Contributions in Vision and Language Models &amp; Tasks](https://doi.org/10.18653/v1/2023.acl-long.223) | ACL 2023 | [code](https://github.com/Heidelberg-NLP/MM-SHAP) |
| [Multimodal Prompting with Missing Modalities for Visual Recognition](https://doi.org/10.1109/CVPR52729.2023.01435) | CVPR 2023 | [code](https://github.com/YiLunLee/missing_aware_prompts) |
| [Towards Vision-Language Mechanistic Interpretability: A Causal Tracing Tool for BLIP](https://openaccess.thecvf.com/content/ICCV2023W/CLVL/html/Palit_Towards_Vision-Language_Mechanistic_Interpretability_A_Causal_Tracing_Tool_for_BLIP_ICCVW_2023_paper.html) | ICCV 2023 Workshops (CLVL) (W) | [code](https://github.com/vedantpalit/Towards-Vision-Language-Mechanistic-Interpretability) |
| [Are Multimodal Transformers Robust to Missing Modality?](https://doi.org/10.1109/CVPR52688.2022.01764) | CVPR 2022 | — |
| [Reliable Visual Question Answering: Abstain Rather Than Answer Incorrectly](https://doi.org/10.1007/978-3-031-20059-5_9) | ECCV 2022 | [code](https://github.com/facebookresearch/reliable_vqa) |
| [Generic Attention-model Explainability for Interpreting Bi-Modal and Encoder-Decoder Transformers](https://doi.org/10.1109/ICCV48922.2021.00045) | ICCV 2021 | [code](https://github.com/hila-chefer/Transformer-MM-Explainability) |
| [SMIL: Multimodal Learning with Severely Missing Modality](https://doi.org/10.1609/aaai.v35i3.16330) | AAAI 2021 | — |
| [Vision-and-Language or Vision-for-Language? On Cross-Modal Influence in Multimodal Transformers](https://doi.org/10.18653/v1/2021.emnlp-main.775) | EMNLP 2021 | — |
| [Words Aren't Enough, Their Order Matters: On the Robustness of Grounding Visual Referring Expressions](https://doi.org/10.18653/v1/2020.acl-main.586) | ACL 2020 | [code](https://github.com/aws/aws-refcocog-adv) |
| [Fooling Vision and Language Models Despite Localization and Attention Mechanism](https://doi.org/10.1109/CVPR.2018.00520) | CVPR 2018 | — |
| [Object Hallucination in Image Captioning](https://doi.org/10.18653/v1/D18-1437) | EMNLP 2018 | — |
| [Visual Referring Expression Recognition: What Do Systems Actually Learn?](https://doi.org/10.18653/v1/N18-2123) | NAACL-HLT 2018 (short) | — |
| [Grad-CAM: Visual Explanations from Deep Networks via Gradient-Based Localization](https://doi.org/10.1109/ICCV.2017.74) | ICCV 2017 | [code](https://github.com/ramprs/grad-cam) |

</details>

<details><summary><b>Supporting works</b> (5)</summary>

| Paper | Venue | Code or project |
|---|---|---|
| [Reducing Hallucinations in Large Vision-Language Models via Latent Space Steering](https://proceedings.iclr.cc/paper_files/paper/2025/hash/b4008025c2182bfe16fcc8566ee14d64-Abstract-Conference.html) | ICLR 2025 | [code](https://github.com/shengliu66/VTI) |
| [Robust Multimodal Large Language Models Against Modality Conflict](https://proceedings.mlr.press/v267/zhang25dq.html) | ICML 2025 (PMLR 267) | [code](https://github.com/zmzhang2000/MMMC) |
| [Why Is Spatial Reasoning Hard for VLMs? An Attention Mechanism Perspective on Focus Areas](https://proceedings.mlr.press/v267/chen25cr.html) | ICML 2025 (PMLR 267) | [code](https://github.com/shiqichen17/AdaptVis) |
| [SpatialVLM: Endowing Vision-Language Models with Spatial Reasoning Capabilities](https://doi.org/10.1109/CVPR52733.2024.01370) | CVPR 2024 | — |
| [Segment Anything](https://doi.org/10.1109/ICCV51070.2023.00371) | ICCV 2023 | [project](https://segment-anything.com) |

</details>

<a id="video"></a>

## 🎬 Video

**88 records** · 70 methods · 11 datasets and benchmarks · 5 analyses and audits · 2 supporting works

<details open><summary><b>Datasets and benchmarks</b> (11)</summary>

| Paper | Venue | Code or project |
|---|---|---|
| [Distinguishing semantically similar queries in temporal video grounding via LLM-generated query](https://doi.org/10.1007/s00530-025-02147-z) | Multimedia Systems 2026 (vol. 32, no. 2, art. 98) | — |
| [V-STaR: Benchmarking Video-LLMs on Video Spatio-Temporal Reasoning](https://openaccess.thecvf.com/content/CVPR2026F/html/Cheng_V-STaR_Benchmarking_Video-LLMs_on_Video_Spatio-Temporal_Reasoning_CVPRF_2026_paper.html) | CVPR 2026 Findings | — |
| [VideoZeroBench: Probing the Limits of Video MLLMs with Spatio-Temporal Evidence Verification](https://arxiv.org/abs/2604.01569) | arXiv ⚠️ | — |
| [CG-Bench: Clue-grounded Question Answering Benchmark for Long Video Understanding](https://proceedings.iclr.cc/paper_files/paper/2025/hash/70fa5df8e3300dc30bf19bee44a56155-Abstract-Conference.html) | ICLR 2025 | — |
| [Can I Trust Your Answer? Visually Grounded Video Question Answering](https://openaccess.thecvf.com/content/CVPR2024/html/Xiao_Can_I_Trust_Your_Answer_Visually_Grounded_Video_Question_Answering_CVPR_2024_paper.html) | CVPR 2024 | — |
| [Described Spatial-Temporal Video Detection](https://arxiv.org/abs/2407.05610) | arXiv ⚠️ | — |
| [ReXTime: A Benchmark Suite for Reasoning-Across-Time in Videos](https://doi.org/10.52202/079017-0900) | NeurIPS 2024 (Datasets and Benchmarks Track) | [code](https://github.com/ReXTime/ReXTime) |
| [A Closer Look at Debiased Temporal Sentence Grounding in Videos: Dataset, Metric, and Approach](https://doi.org/10.1145/3565573) | ACM TOMM 2023 | [code](https://github.com/yytzsy/grounding_changing_distribution) |
| [RefEgo: Referring Expression Comprehension Dataset from First-Person Perception of Ego4D](https://doi.org/10.1109/iccv51070.2023.01396) | ICCV 2023 | [code](https://github.com/shuheikurita/RefEgo) |
| [Robustness Analysis of Video-Language Models Against Visual and Language Perturbations](https://doi.org/10.52202/068431-2493) | NeurIPS 2022 Datasets and Benchmarks | — |
| [YouRefIt: Embodied Reference Understanding With Language and Gesture](https://openaccess.thecvf.com/content/ICCV2021/html/Chen_YouRefIt_Embodied_Reference_Understanding_With_Language_and_Gesture_ICCV_2021_paper.html) | ICCV 2021 | — |

</details>

<details><summary><b>Methods</b> (70)</summary>

| Paper | Venue | Type | Code or project |
|---|---|---|---|
| [Adaptive Evidential Learning for Temporal-Semantic Robustness in Moment Retrieval](https://doi.org/10.1609/aaai.v40i7.37414) | AAAI 2026 | E2 · Dense fusion | [code](https://github.com/KaijingOfficial/DEMR) |
| [Conformal Coverage Guarantees for Any Video Temporal Grounder](https://arxiv.org/abs/2608.07434) | arXiv ⚠️ | E9 · Training-free composition | — |
| [GREx: Generalized Referring Expression Segmentation, Comprehension, and Generation](https://doi.org/10.1007/s11263-026-02729-y) | IJCV 2026 (vol. 134, issue 2) | E3 · Query-based set prediction | [code](https://henghuiding.github.io/GREx) |
| [HERO: Hierarchical Embedding-Refinement for Open-Vocabulary Temporal Sentence Grounding in Videos](https://arxiv.org/abs/2603.06732) | arXiv ⚠️ | E2 · Dense fusion | [code](https://github.com/TTingHan-HDU/HERO) |
| [Knowledge-Preserved Model Tuning in Null-Space for Robust Spatio-Temporal Video Grounding](https://doi.org/10.1109/ICME66108.2026.11791562) | ICME 2026 | E3 · Query-based set prediction | — |
| [Learning to Refuse: Refusal-Aware Reinforcement Fine-Tuning for Hard-Irrelevant Queries in Video Temporal Grounding](https://openaccess.thecvf.com/content/CVPR2026/html/Lee_Learning_to_Refuse_Refusal-Aware_Reinforcement_Fine-Tuning_for_Hard-Irrelevant_Queries_in_CVPR_2026_paper.html) | CVPR 2026 | E8 · Agentic or RL reasoning | — |
| [LLM-Powered Query Expansion for Enhancing Boundary Prediction in Language-Driven Action Localization](https://doi.org/10.1007/s11263-026-03083-9) | IJCV 2026 | E2 · Dense fusion | — |
| [Multi-Agent Target-Existence Verification and Learned Mask Geometry Refinement: Winning Report of the MeViS-Text Track at the 8th LSVOS Challenge 2026](https://arxiv.org/abs/2608.11458) | arXiv ⚠️ | E8 · Agentic or RL reasoning | — |
| [Open-o3-Video: Grounded Video Reasoning with Explicit Spatio-Temporal Evidence](https://proceedings.mlr.press/v306/meng26e.html) | ICML 2026 (PMLR 306) | E8 · Agentic or RL reasoning | — |
| [Sa2VA: Marrying SAM2 with MLLM for Dense Grounded Understanding of Images and Videos](https://doi.org/10.1109/TPAMI.2026.3720379) | IEEE TPAMI 2026 | E7 · Mask token | [code](https://github.com/Bytedance/Sa2VA) |
| [SAM 3: Segment Anything with Concepts](https://proceedings.iclr.cc/paper_files/paper/2026/hash/e0982cbc81401df3430ee1ff780dc7a2-Abstract-Conference.html) | ICLR 2026 | E5 · Promptable segmenter and adapter | [code](https://github.com/facebookresearch/sam3) |
| [SeqAlign3DVG: A Sequence-Aligned Benchmark and Voxel Reasoning Framework for 3D Visual Grounding](https://arxiv.org/abs/2608.30451) | arXiv ⚠️ | E2 · Dense fusion | — |
| [Towards Unified Vision-Language Models with Incomplete Multi-Modal Inputs](https://doi.org/10.1609/aaai.v40i5.37387) | AAAI 2026 | E1 · Proposal and ranking | — |
| [What You Ask is What You Ground: Bridging Question Intent to Temporal Evidence for Grounded VideoQA](https://arxiv.org/abs/2608.15708) | arXiv ⚠️ | E2 · Dense fusion | — |
| [Knowing Your Target: Target-Aware Transformer Makes Better Spatio-Temporal Video Grounding](https://openreview.net/forum?id=WOzffPgVjF) | ICLR 2025 | E3 · Query-based set prediction | [code](https://github.com/HengLan/TA-STVG) |
| [Language Prompt for Autonomous Driving](https://doi.org/10.1609/aaai.v39i8.32902) | AAAI 2025 | E3 · Query-based set prediction | [code](https://github.com/wudongming97/Prompt4Driving) |
| [MeViS: A Multi-Modal Dataset for Referring Motion Expression Video Segmentation](https://doi.org/10.1109/tpami.2025.3600507) | IEEE TPAMI 2025 | E7 · Mask token | [code](https://henghuiding.com/MeViS/) |
| [Moment of Untruth: Dealing with Negative Queries in Video Moment Retrieval](https://doi.org/10.1109/wacv61041.2025.00521) | WACV 2025 | E3 · Query-based set prediction | [code](https://github.com/keflanagan/MomentofUntruth) |
| [MPG-SAM 2: Adapting SAM 2 with Mask Priors and Global Context for Referring Video Object Segmentation](https://openaccess.thecvf.com/content/ICCV2025/html/Rong_MPG-SAM_2_Adapting_SAM_2_with_Mask_Priors_and_Global_ICCV_2025_paper.html) | ICCV 2025 | E5 · Promptable segmenter and adapter | [code](https://github.com/rongfu-dsb/MPG-SAM2) |
| [Number it: Temporal Grounding Videos like Flipping Manga](https://doi.org/10.1109/cvpr52734.2025.01284) | CVPR 2025 | E9 · Training-free composition | [code](https://github.com/yongliang-wu/NumPro) |
| [Qwen2.5-VL Technical Report](https://arxiv.org/abs/2502.13923) | arXiv ⚠️ | E6 · Coordinates as text | [code](https://github.com/QwenLM/Qwen2.5-VL) |
| [SAMWISE: Infusing Wisdom in SAM2 for Text-Driven Video Segmentation](https://openaccess.thecvf.com/content/CVPR2025/html/Cuttano_SAMWISE_Infusing_Wisdom_in_SAM2_for_Text-Driven_Video_Segmentation_CVPR_2025_paper.html) | CVPR 2025 | E5 · Promptable segmenter and adapter | [code](https://github.com/ClaudiaCuttano/SAMWISE) |
| [The Devil is in the Spurious Correlations: Boosting Moment Retrieval with Dynamic Learning](https://openaccess.thecvf.com/content/ICCV2025/html/Zhou_The_Devil_is_in_the_Spurious_Correlations_Boosting_Moment_Retrieval_ICCV_2025_paper.html) | ICCV 2025 | E3 · Query-based set prediction | — |
| [Time-R1: Post-Training Large Vision Language Model for Temporal Video Grounding](https://doi.org/10.52202/085713-2793) | NeurIPS 2025 | E8 · Agentic or RL reasoning | — |
| [TRACE: Temporal Grounding Video LLM via Causal Event Modeling](https://openreview.net/forum?id=14fFV0chUS) | ICLR 2025 | E6 · Coordinates as text | [code](https://github.com/gyxxyg/TRACE) |
| [UniVG-R1: Reasoning Guided Universal Visual Grounding with Reinforcement Learning](https://arxiv.org/abs/2505.14231) | arXiv ⚠️ | E8 · Agentic or RL reasoning | [project](https://amap-ml.github.io/UniVG-R1-page/) |
| [VideoGLaMM: A Large Multimodal Model for Pixel-Level Visual Grounding in Videos](https://doi.org/10.1109/cvpr52734.2025.01773) | CVPR 2025 | E7 · Mask token | — |
| [ViLLa: Video Reasoning Segmentation with Large Language Model](https://openaccess.thecvf.com/content/ICCV2025/html/Zheng_ViLLa_Video_Reasoning_Segmentation_with_Large_Language_Model_ICCV_2025_paper.html) | ICCV 2025 | E7 · Mask token | — |
| [Beyond Uncertainty: Evidential Deep Learning for Robust Video Temporal Grounding](https://arxiv.org/abs/2408.16272) | arXiv ⚠️ | E2 · Dense fusion | [code](https://kaijing.space/SRAM/) |
| [Context-Guided Spatio-Temporal Video Grounding](https://openaccess.thecvf.com/content/CVPR2024/html/Gu_Context-Guided_Spatio-Temporal_Video_Grounding_CVPR_2024_paper.html) | CVPR 2024 | E3 · Query-based set prediction | [code](https://github.com/HengLan/CGSTVG) |
| [Decoupling Static and Hierarchical Motion Perception for Referring Video Segmentation](https://openaccess.thecvf.com/content/CVPR2024/html/He_Decoupling_Static_and_Hierarchical_Motion_Perception_for_Referring_Video_Segmentation_CVPR_2024_paper.html) | CVPR 2024 | E3 · Query-based set prediction | [code](https://github.com/heshuting555/DsHmp) |
| [iKUN: Speak to Trackers without Retraining](https://openaccess.thecvf.com/content/CVPR2024/html/Du_iKUN_Speak_to_Trackers_without_Retraining_CVPR_2024_paper.html) | CVPR 2024 | E4 · Open-set pretraining | [code](https://github.com/dyhBUPT/iKUN) |
| [Matcher: Segment Anything with One Shot Using All-Purpose Feature Matching](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4df9a5e6bad9e64ebcea453e031142bb-Abstract-Conference.html) | ICLR 2024 | E9 · Training-free composition | [code](https://github.com/aim-uofa/Matcher) |
| [Momentor: Advancing Video Large Language Model with Fine-Grained Temporal Reasoning](https://proceedings.mlr.press/v235/qian24a.html) | ICML 2024 | E6 · Coordinates as text | [code](https://github.com/DCDmllm/Momentor) |
| [One Token to Seg Them All: Language Instructed Reasoning Segmentation in Videos](https://proceedings.neurips.cc/paper_files/paper/2024/hash/0cf3e7eefb9d643e93e16ff1d94090a7-Abstract-Conference.html) | NeurIPS 2024 | E7 · Mask token | [code](https://github.com/showlab/VideoLISA) |
| [Personalize Segment Anything Model with One Shot](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4f44e5c82dc7b0ba4472083e5dedb08e-Abstract-Conference.html) | ICLR 2024 | E9 · Training-free composition | [code](https://github.com/ZrrSkywalker/Personalize-SAM) |
| [SnAG: Scalable and Accurate Video Grounding](https://openaccess.thecvf.com/content/CVPR2024/html/Mu_SnAG_Scalable_and_Accurate_Video_Grounding_CVPR_2024_paper.html) | CVPR 2024 | E2 · Dense fusion | [code](https://github.com/fmu2/snag_release) |
| [TimeChat: A Time-sensitive Multimodal Large Language Model for Long Video Understanding](https://doi.org/10.1109/cvpr52733.2024.01357) | CVPR 2024 | E6 · Coordinates as text | [code](https://github.com/RenShuhuai-Andy/TimeChat) |
| [VISA: Reasoning Video Object Segmentation via Large Language Models](https://doi.org/10.1007/978-3-031-72633-0_6) | ECCV 2024 | E7 · Mask token | [code](https://github.com/cilinyan/VISA) |
| [Visual In-Context Prompting](https://doi.org/10.1109/CVPR52733.2024.01222) | CVPR 2024 | E3 · Query-based set prediction | [code](https://github.com/UX-Decoder/DINOv) |
| [VTimeLLM: Empower LLM to Grasp Video Moments](https://doi.org/10.1109/cvpr52733.2024.01353) | CVPR 2024 | E6 · Coordinates as text | [code](https://github.com/huangb23/VTimeLLM) |
| [Correlation-Guided Query-Dependency Calibration for Video Temporal Grounding](https://arxiv.org/abs/2311.08835) | arXiv ⚠️ | E3 · Query-based set prediction | [code](https://github.com/wjun0830/CGDETR) |
| [Knowing Where to Focus: Event-aware Transformer for Video Grounding](https://openaccess.thecvf.com/content/ICCV2023/html/Jang_Knowing_Where_to_Focus_Event-aware_Transformer_for_Video_Grounding_ICCV_2023_paper.html) | ICCV 2023 | E3 · Query-based set prediction | [code](https://github.com/jinhyunj/EaTR) |
| [MeViS: A Large-scale Benchmark for Video Segmentation with Motion Expressions](https://doi.org/10.1109/iccv51070.2023.00254) | ICCV 2023 | E3 · Query-based set prediction | [code](https://henghuiding.github.io/MeViS/) |
| [MomentDiff: Generative Video Moment Retrieval from Random to Real](https://proceedings.neurips.cc/paper_files/paper/2023/hash/d01bda31bbcd780774ff15b534e03c40-Abstract-Conference.html) | NeurIPS 2023 | E3 · Query-based set prediction | [code](https://github.com/IMCCretrieval/MomentDiff) |
| [OnlineRefer: A Simple Online Baseline for Referring Video Object Segmentation](https://openaccess.thecvf.com/content/ICCV2023/html/Wu_OnlineRefer_A_Simple_Online_Baseline_for_Referring_Video_Object_Segmentation_ICCV_2023_paper.html) | ICCV 2023 | E3 · Query-based set prediction | [code](https://github.com/wudongming97/OnlineRefer) |
| [PolyFormer: Referring Image Segmentation as Sequential Polygon Generation](https://doi.org/10.1109/CVPR52729.2023.01789) | CVPR 2023 | E2 · Dense fusion | [code](https://polyformer.github.io/) |
| [Referring Multi-Object Tracking](https://doi.org/10.1109/cvpr52729.2023.01406) | CVPR 2023 | E3 · Query-based set prediction | [code](https://github.com/wudongming97/RMOT) |
| [Robust Referring Video Object Segmentation with Cyclic Structural Consensus](https://openaccess.thecvf.com/content/ICCV2023/html/Li_Robust_Referring_Video_Object_Segmentation_with_Cyclic_Structural_Consensus_ICCV_2023_paper.html) | ICCV 2023 | E3 · Query-based set prediction | — |
| [SegGPT: Towards Segmenting Everything In Context](https://doi.org/10.1109/ICCV51070.2023.00110) | ICCV 2023 | E2 · Dense fusion | [code](https://github.com/baaivision/Painter) |
| [Spectrum-guided Multi-granularity Referring Video Object Segmentation](https://openaccess.thecvf.com/content/ICCV2023/html/Miao_Spectrum-guided_Multi-granularity_Referring_Video_Object_Segmentation_ICCV_2023_paper.html) | ICCV 2023 | E3 · Query-based set prediction | [code](https://github.com/bo-miao/SgMg) |
| [u-LLaVA: Unifying Multi-Modal Tasks via Large Language Model](https://arxiv.org/abs/2311.05348) | arXiv ⚠️ | E7 · Mask token | [code](https://github.com/OPPOMKLab/u-LLaVA) |
| [Universal Instance Perception as Object Discovery and Retrieval](https://doi.org/10.1109/CVPR52729.2023.01471) | CVPR 2023 | E3 · Query-based set prediction | [code](https://github.com/MasterBin-IIAU/UNINEXT) |
| [UniVTG: Towards Unified Video-Language Temporal Grounding](https://doi.org/10.1109/iccv51070.2023.00262) | ICCV 2023 | E4 · Open-set pretraining | [code](https://github.com/showlab/UniVTG) |
| [Embracing Consistency: A One-Stage Approach for Spatio-Temporal Video Grounding](https://papers.nips.cc/paper_files/paper/2022/hash/bc18c538d983cea434f9281148d43e1e-Abstract-Conference.html) | NeurIPS 2022 | E3 · Query-based set prediction | [code](https://github.com/jy0205/STCAT) |
| [End-to-End Referring Video Object Segmentation with Multimodal Transformers](https://openaccess.thecvf.com/content/CVPR2022/html/Botach_End-to-End_Referring_Video_Object_Segmentation_With_Multimodal_Transformers_CVPR_2022_paper.html) | CVPR 2022 | E3 · Query-based set prediction | [code](https://github.com/mttr2021/MTTR) |
| [Human-Centric Spatio-Temporal Video Grounding With Visual Transformers](https://doi.org/10.1109/tcsvt.2021.3085907) | IEEE TCSVT 2022 | E1 · Proposal and ranking | — |
| [Language as Queries for Referring Video Object Segmentation](https://doi.org/10.1109/cvpr52688.2022.00492) | CVPR 2022 | E3 · Query-based set prediction | [code](https://github.com/wjn922/ReferFormer) |
| [Negative Sample Matters: A Renaissance of Metric Learning for Temporal Grounding](https://doi.org/10.1609/aaai.v36i3.20163) | AAAI 2022 | E4 · Open-set pretraining | [code](https://github.com/MCG-NJU/MMN) |
| [Thinking Inside Uncertainty: Interest Moment Perception for Diverse Temporal Grounding](https://doi.org/10.1109/tcsvt.2022.3179314) | IEEE TCSVT 2022 | E2 · Dense fusion | — |
| [TubeDETR: Spatio-Temporal Video Grounding with Transformers](https://doi.org/10.1109/cvpr52688.2022.01595) | CVPR 2022 | E3 · Query-based set prediction | — |
| [Video Activity Localisation with Uncertainties in Temporal Boundary](https://www.ecva.net/papers/eccv_2022/papers_ECCV/html/2818_ECCV_2022_paper.php) | ECCV 2022 | E2 · Dense fusion | — |
| [Detecting Moments and Highlights in Videos via Natural Language Queries](https://proceedings.neurips.cc/paper_files/paper/2021/hash/62e0973455fd26eb03e91d5741a4a3bb-Abstract.html) | NeurIPS 2021 | E3 · Query-based set prediction | [code](https://github.com/jayleicn/moment_detr) |
| [Learning 2D Temporal Adjacent Networks for Moment Localization with Natural Language](https://doi.org/10.1609/aaai.v34i07.6984) | AAAI 2020 | E1 · Proposal and ranking | [code](https://github.com/microsoft/2D-TAN) |
| [Span-based Localizing Network for Natural Language Video Localization](https://doi.org/10.18653/v1/2020.acl-main.585) | ACL 2020 | E2 · Dense fusion | [code](https://github.com/IsaacChanghau/VSLNet) |
| [URVOS: Unified Referring Video Object Segmentation Network with a Large-Scale Benchmark](https://doi.org/10.1007/978-3-030-58555-6_13) | ECCV 2020 | E2 · Dense fusion | — |
| [Where Does It Exist: Spatio-Temporal Video Grounding for Multi-Form Sentences](https://doi.org/10.1109/cvpr42600.2020.01068) | CVPR 2020 | E1 · Proposal and ranking | — |
| [Actor and Action Video Segmentation from a Sentence](https://doi.org/10.1109/cvpr.2018.00624) | CVPR 2018 | E2 · Dense fusion | — |
| [Localizing Moments in Video with Natural Language](https://doi.org/10.1109/iccv.2017.618) | ICCV 2017 | E1 · Proposal and ranking | — |
| [TALL: Temporal Activity Localization via Language Query](https://doi.org/10.1109/iccv.2017.563) | ICCV 2017 | E1 · Proposal and ranking | — |

</details>

<details><summary><b>Analyses and audits</b> (5)</summary>

| Paper | Venue | Code or project |
|---|---|---|
| [Investigating Query-Insensitive Behavior in Spatio-Temporal Video Grounding](https://doi.org/10.18653/2026.findings-emnlp.2423) | Findings of EMNLP 2026 | — |
| [On the Consistency of Video Large Language Models in Temporal Comprehension](https://openaccess.thecvf.com/content/CVPR2025/html/Jung_On_the_Consistency_of_Video_Large_Language_Models_in_Temporal_CVPR_2025_paper.html) | CVPR 2025 | [code](https://github.com/minjoong507/Consistency-of-Video-LLM) |
| [A Closer Look at Temporal Sentence Grounding in Videos: Dataset and Metric](https://doi.org/10.1145/3475723.3484247) | ACM MM 2021 Workshop (HUMA) (W) | — |
| [SNEAK: Synonymous Sentences-Aware Adversarial Attack on Natural Language Video Localization](https://arxiv.org/abs/2112.04154) | arXiv ⚠️ | — |
| [Uncovering Hidden Challenges in Query-Based Video Moment Retrieval](https://doi.org/10.5244/c.34.84) | BMVC 2020 | [code](https://mayu-ot.github.io/hidden-challenges-MR) |

</details>

<details><summary><b>Supporting works</b> (2)</summary>

| Paper | Venue | Code or project |
|---|---|---|
| [SAM 2: Segment Anything in Images and Videos](https://proceedings.iclr.cc/paper_files/paper/2025/hash/45c1f6a8cbf2da59ebf2c802b4f742cd-Abstract-Conference.html) | ICLR 2025 | [project](https://ai.meta.com/sam2) |
| [When Thinking Drifts: Evidential Grounding for Robust Video Reasoning](https://proceedings.neurips.cc/paper_files/paper/2025/hash/788f0d336eeddf698c8d527b1794fca4-Abstract-Conference.html) | NeurIPS 2025 | — |

</details>

<a id="audio-and-audio-visual"></a>

## 🔊 Audio and audio-visual

**71 records** · 55 methods · 10 datasets and benchmarks · 5 analyses and audits · 1 supporting work

<details open><summary><b>Datasets and benchmarks</b> (10)</summary>

| Paper | Venue | Code or project |
|---|---|---|
| [ANCHOR: Audio-Visually Grounded Chain-of-Thought Reasoning Benchmark](https://arxiv.org/abs/2610.22964) | arXiv ⚠️ | — |
| [AVID: A Benchmark for Omni-Modal Audio-Visual Inconsistency Understanding via Agent-Driven Construction](https://arxiv.org/abs/2604.13593) | arXiv ⚠️ | [code](https://github.com/czx1220/AVID-bench) |
| [AVTrace: Diagnosing Audio-Visual Temporal Reasoning in Omni Models](https://arxiv.org/abs/2609.19991) | arXiv ⚠️ | — |
| [EvaOmni: An Evidence-Grounded Benchmark for Audio-Visual Reasoning](https://arxiv.org/abs/2610.28444) | arXiv ⚠️ | — |
| [Video-HolmesV2: Can MLLMs Reason with Spatio-Temporal Audio-Visual Evidence in Long Videos?](https://arxiv.org/abs/2609.17248) | arXiv ⚠️ | — |
| [AVHBench: A Cross-Modal Hallucination Benchmark for Audio-Visual Large Language Models](https://proceedings.iclr.cc/paper_files/paper/2025/hash/3cc685788a311fa35d8d41df93e288ca-Abstract-Conference.html) | ICLR 2025 | [code](https://github.com/kaist-ami/AVHBench) |
| [AVTrustBench: Assessing and Enhancing Reliability and Robustness in Audio-Visual LLMs](https://doi.org/10.1109/ICCV51701.2025.00156) | ICCV 2025 | — |
| [What's Making That Sound Right Now? Video-centric Audio-Visual Localization](https://openaccess.thecvf.com/content/ICCV2025/html/Choi_Whats_Making_That_Sound_Right_Now_Video-centric_Audio-Visual_Localization_ICCV_2025_paper.html) | ICCV 2025 | — |
| [R2-Bench: Benchmarking the Robustness of Referring Perception Models Under Perturbations](https://doi.org/10.1007/978-3-031-72673-6_12) | ECCV 2024 | — |
| [Ego4D: Around the World in 3,000 Hours of Egocentric Video](https://doi.org/10.1109/cvpr52688.2022.01842) | CVPR 2022 | [code](https://ego4d-data.org/) |

</details>

<details><summary><b>Methods</b> (55)</summary>

| Paper | Venue | Type | Code or project |
|---|---|---|---|
| [Do Audio-Visual Segmentation Models Truly Segment Sounding Objects?](https://doi.org/10.1609/aaai.v40i8.37542) | AAAI 2026 | E2 · Dense fusion | — |
| [Hearing and Seeing Through CLIP: A Framework for Self-Supervised Sound Source Localization](https://doi.org/10.1007/s11263-025-02687-x) | IJCV 2026 (vol. 134(4)) | E4 · Open-set pretraining | — |
| [R-AVST: Empowering Video-LLMs with Fine-Grained Spatio-Temporal Reasoning in Complex Audio-Visual Scenarios](https://doi.org/10.1609/aaai.v40i9.37704) | AAAI 2026 | E8 · Agentic or RL reasoning | [code](https://github.com/zhlllau/R-AVST) |
| [Audio Does Matter: Importance-Aware Multi-Granularity Fusion for Video Moment Retrieval](https://doi.org/10.1145/3746027.3754982) | ACM MM 2025 | E2 · Dense fusion | [code](https://github.com/HuiGuanLab/IMG) |
| [Audio-Visual Instance Segmentation](https://doi.org/10.1109/cvpr52734.2025.01265) | CVPR 2025 | E3 · Query-based set prediction | — |
| [Audio-Visual Segmentation with Semantics](https://doi.org/10.1007/s11263-024-02261-x) | IJCV 2025 (vol. 133(4), online 2024) | E2 · Dense fusion | [code](https://github.com/OpenNLPLab/AVSBench) |
| [Crab: A Unified Audio-Visual Scene Understanding Model with Explicit Cooperation](https://doi.org/10.1109/cvpr52734.2025.01752) | CVPR 2025 | E7 · Mask token | [code](https://github.com/GeWu-Lab/Crab) |
| [Detect Any Sound: Open-Vocabulary Sound Event Detection with Multi-Modal Queries](https://doi.org/10.1145/3746027.3755574) | ACM MM 2025 | E3 · Query-based set prediction | — |
| [Empowering LLMs with Pseudo-Untrimmed Videos for Audio-Visual Temporal Understanding](https://doi.org/10.1609/aaai.v39i7.32784) | AAAI 2025 | E6 · Coordinates as text | — |
| [Language-based Audio Moment Retrieval](https://doi.org/10.1109/icassp49660.2025.10890873) | ICASSP 2025 | E3 · Query-based set prediction | — |
| [Learning from Silence and Noise for Visual Sound Source Localization](https://bmvc2025.bmva.org/proceedings/364/) | BMVC 2025 | E4 · Open-set pretraining | — |
| [LongVALE: Vision-Audio-Language-Event Benchmark Towards Time-Aware Omni-Modal Perception of Long Videos](https://doi.org/10.1109/cvpr52734.2025.01766) | CVPR 2025 | E6 · Coordinates as text | — |
| [Robust Audio-Visual Segmentation via Audio-Guided Visual Convergent Alignment](https://openaccess.thecvf.com/content/CVPR2025/html/Liu_Robust_Audio-Visual_Segmentation_via_Audio-Guided_Visual_Convergent_Alignment_CVPR_2025_paper.html) | CVPR 2025 | E2 · Dense fusion | — |
| [SAM2-LOVE: Segment Anything Model 2 in Language-aided Audio-Visual Scenes](https://doi.org/10.1109/cvpr52734.2025.02694) | CVPR 2025 | E5 · Promptable segmenter and adapter | — |
| [Seeing Speech and Sound: Distinguishing and Locating Audio Sources in Visual Scenes](https://doi.org/10.1109/cvpr52734.2025.01264) | CVPR 2025 | E4 · Open-set pretraining | — |
| [Towards Omnimodal Expressions and Reasoning in Referring Audio-Visual Segmentation](https://doi.org/10.1109/iccv51701.2025.02096) | ICCV 2025 | E7 · Mask token | — |
| [Towards Open-Vocabulary Audio-Visual Event Localization](https://doi.org/10.1109/cvpr52734.2025.00783) | CVPR 2025 | E4 · Open-set pretraining | [code](https://github.com/jasongief/OV-AVEL) |
| [TSAM: Temporal SAM Augmented with Multimodal Prompts for Referring Audio-Visual Segmentation](https://doi.org/10.1109/cvpr52734.2025.02230) | CVPR 2025 | E5 · Promptable segmenter and adapter | — |
| [Watch and Listen: Understanding Audio-Visual-Speech Moments with Multimodal LLM](https://doi.org/10.52202/085713-4307) | NeurIPS 2025 | E6 · Coordinates as text | — |
| [AVSegFormer: Audio-Visual Segmentation with Transformer](https://doi.org/10.1609/aaai.v38i11.29104) | AAAI 2024 | E3 · Query-based set prediction | — |
| [BAVS: Bootstrapping Audio-Visual Segmentation by Integrating Foundation Knowledge](https://doi.org/10.1109/tmm.2024.3405622) | IEEE TMM 2024 (vol. 26) | E1 · Proposal and ranking | — |
| [Can CLIP Help Sound Source Localization?](https://doi.org/10.1109/wacv57701.2024.00561) | WACV 2024 | E4 · Open-set pretraining | — |
| [Cooperation Does Matter: Exploring Multi-Order Bilateral Relations for Audio-Visual Segmentation](https://doi.org/10.1109/cvpr52733.2024.02562) | CVPR 2024 | E3 · Query-based set prediction | — |
| [CPM: Class-Conditional Prompting Machine for Audio-Visual Segmentation](https://doi.org/10.1007/978-3-031-72684-2_25) | ECCV 2024 | E3 · Query-based set prediction | — |
| [GroundingGPT: Language Enhanced Multi-modal Grounding Model](https://doi.org/10.18653/v1/2024.acl-long.360) | ACL 2024 (Long Papers) | E6 · Coordinates as text | — |
| [MEERKAT: Audio-Visual Large Language Model for Grounding in Space and Time](https://doi.org/10.1007/978-3-031-73039-9_4) | ECCV 2024 | E6 · Coordinates as text | [code](https://github.com/schowdhury671/meerkat) |
| [Prompting Segmentation with Sound Is Generalizable Audio-Visual Source Localizer](https://doi.org/10.1609/aaai.v38i6.28378) | AAAI 2024 | E5 · Promptable segmenter and adapter | — |
| [Ref-AVS: Refer and Segment Objects in Audio-Visual Scenes](https://doi.org/10.1007/978-3-031-72904-1_12) | ECCV 2024 | E3 · Query-based set prediction | [code](https://github.com/GeWu-Lab/Ref-AVS) |
| [Stepping Stones: A Progressive Training Strategy for Audio-Visual Semantic Segmentation](https://doi.org/10.1007/978-3-031-73464-9_19) | ECCV 2024 | E3 · Query-based set prediction | — |
| [Towards Weakly Supervised Text-to-Audio Grounding](https://doi.org/10.1109/tmm.2024.3443614) | IEEE TMM 2024 (vol. 26) | E4 · Open-set pretraining | — |
| [TR-DETR: Task-Reciprocal Transformer for Joint Moment Retrieval and Highlight Detection](https://doi.org/10.1609/aaai.v38i5.28304) | AAAI 2024 | E3 · Query-based set prediction | [code](https://github.com/mingyao1120/TR-DETR) |
| [Unraveling Instance Associations: A Closer Look for Audio-Visual Segmentation](https://doi.org/10.1109/cvpr52733.2024.02502) | CVPR 2024 | E2 · Dense fusion | [code](https://github.com/cyh-0/CAVP) |
| [Unveiling and Mitigating Bias in Audio Visual Segmentation](https://doi.org/10.1145/3664647.3680802) | ACM MM 2024 | E3 · Query-based set prediction | — |
| [CATR: Combinatorial-Dependence Audio-Queried Transformer for Audio-Visual Video Segmentation](https://doi.org/10.1145/3581783.3611724) | ACM MM 2023 | E3 · Query-based set prediction | — |
| [Dense-Localizing Audio-Visual Events in Untrimmed Videos: A Large-Scale Benchmark and Baseline](https://doi.org/10.1109/cvpr52729.2023.02197) | CVPR 2023 | E2 · Dense fusion | — |
| [Investigating Pooling Strategies and Loss Functions for Weakly-Supervised Text-to-Audio Grounding via Contrastive Learning](https://doi.org/10.1109/icasspw59220.2023.10192960) | ICASSP 2023 Workshops (ICASSPW) (W) | E4 · Open-set pretraining | — |
| [Learning Audio-Visual Source Localization via False Negative Aware Contrastive Learning](https://doi.org/10.1109/cvpr52729.2023.00621) | CVPR 2023 | E4 · Open-set pretraining | — |
| [Multimodal Variational Auto-encoder based Audio-Visual Segmentation](https://doi.org/10.1109/iccv51070.2023.00094) | ICCV 2023 | E2 · Dense fusion | [code](https://github.com/OpenNLPLab/MMVAE-AVS) |
| [Query-Dependent Video Representation for Moment Retrieval and Highlight Detection](https://openaccess.thecvf.com/content/CVPR2023/html/Moon_Query-Dependent_Video_Representation_for_Moment_Retrieval_and_Highlight_Detection_CVPR_2023_paper.html) | CVPR 2023 | E3 · Query-based set prediction | [code](https://github.com/wjun0830/QD-DETR) |
| [Sound Source Localization is All about Cross-Modal Alignment](https://doi.org/10.1109/iccv51070.2023.00715) | ICCV 2023 | E4 · Open-set pretraining | — |
| [A Closer Look at Weakly-Supervised Audio-Visual Source Localization](https://doi.org/10.52202/068431-2720) | NeurIPS 2022 | E4 · Open-set pretraining | [code](https://github.com/stoneMo/SLAVC) |
| [Audio–Visual Segmentation](https://doi.org/10.1007/978-3-031-19836-6_22) | ECCV 2022 | E2 · Dense fusion | [code](https://github.com/OpenNLPLab/AVSBench) |
| [Exploiting Transformation Invariance and Equivariance for Self-supervised Sound Localisation](https://doi.org/10.1145/3503161.3548317) | ACM MM 2022 | E4 · Open-set pretraining | — |
| [Learning Sound Localization Better from Semantically Similar Samples](https://doi.org/10.1109/icassp43922.2022.9747867) | ICASSP 2022 | E4 · Open-set pretraining | — |
| [Localizing Visual Sounds the Easy Way](https://doi.org/10.1007/978-3-031-19836-6_13) | ECCV 2022 | E4 · Open-set pretraining | [code](https://github.com/stoneMo/EZ-VSL) |
| [Mix and Localize: Localizing Sound Sources in Mixtures](https://doi.org/10.1109/cvpr52688.2022.01023) | CVPR 2022 | E4 · Open-set pretraining | — |
| [Localizing Visual Sounds the Hard Way](https://doi.org/10.1109/cvpr46437.2021.01659) | CVPR 2021 | E4 · Open-set pretraining | — |
| [Positive Sample Propagation along the Audio-Visual Event Line](https://doi.org/10.1109/cvpr46437.2021.00833) | CVPR 2021 | E2 · Dense fusion | [code](https://github.com/jasongief/PSP_CVPR_2021) |
| [Text-to-Audio Grounding: Building Correspondence Between Captions and Sound Events](https://doi.org/10.1109/icassp39728.2021.9414834) | ICASSP 2021 | E4 · Open-set pretraining | [code](https://github.com/wsntxxn/TextToAudioGrounding) |
| [Unified Multisensory Perception: Weakly-Supervised Audio-Visual Video Parsing](https://doi.org/10.1007/978-3-030-58580-8_26) | ECCV 2020 | E2 · Dense fusion | — |
| [Audio-Visual Event Localization in Unconstrained Videos](https://doi.org/10.1007/978-3-030-01216-8_16) | ECCV 2018 | E2 · Dense fusion | — |
| [Audio-Visual Scene Analysis with Self-Supervised Multisensory Features](https://doi.org/10.1007/978-3-030-01231-1_39) | ECCV 2018 | E2 · Dense fusion | [code](http://andrewowens.com/multisensory) |
| [Learning to Localize Sound Source in Visual Scenes](https://doi.org/10.1109/cvpr.2018.00458) | CVPR 2018 | E4 · Open-set pretraining | — |
| [Objects that Sound](https://doi.org/10.1007/978-3-030-01246-5_27) | ECCV 2018 | E4 · Open-set pretraining | — |
| [The Sound of Pixels](https://doi.org/10.1007/978-3-030-01246-5_35) | ECCV 2018 | E2 · Dense fusion | — |

</details>

<details><summary><b>Analyses and audits</b> (5)</summary>

| Paper | Venue | Code or project |
|---|---|---|
| [Both-or-Neither: Counterfactual Joint-Evidence Auditing for Reliable Audio-Visual Event Localization](https://doi.org/10.1145/3840475.3841438) | Proceedings of the 1st International Workshop on Joint Audio-Video Comprehension and Generation (ACM MM 2026 Workshop) (W) | — |
| [A Critical Assessment of Visual Sound Source Localization Models Including Negative Audio](https://doi.org/10.1109/ICASSP49660.2025.10890384) | ICASSP 2025 | — |
| [Seeing Sound, Hearing Sight: Uncovering Modality Bias and Conflict of AI models in Sound Localization](https://proceedings.neurips.cc/paper_files/paper/2025/hash/da47bfaf3f3a8d5bbab0d60c5195dc18-Abstract-Conference.html) | NeurIPS 2025 | [code](https://github.com/CuriseJia/SSHS) |
| [Unveiling Visual Biases in Audio-Visual Localization Benchmarks](https://doi.org/10.1007/978-3-031-93806-1_17) | ECCV 2024 Workshops (AVGenL), LNCS 2025 (W) | — |
| [Can Audio-Visual Integration Strengthen Robustness Under Multimodal Attacks?](https://openaccess.thecvf.com/content/CVPR2021/html/Tian_Can_Audio-Visual_Integration_Strengthen_Robustness_Under_Multimodal_Attacks_CVPR_2021_paper.html) | CVPR 2021 | — |

</details>

<details><summary><b>Supporting works</b> (1)</summary>

| Paper | Venue | Code or project |
|---|---|---|
| [MissRAG: Addressing the Missing Modality Challenge in Multimodal Large Language Models](https://doi.org/10.1109/ICCV51701.2025.00308) | ICCV 2025 | [code](https://github.com/aimagelab/MissRAG) |

</details>

<a id="3d-and-spatial"></a>

## 🧊 3D and spatial

**50 records** · 39 methods · 6 datasets and benchmarks · 4 analyses and audits · 1 supporting work

<details open><summary><b>Datasets and benchmarks</b> (6)</summary>

| Paper | Venue | Code or project |
|---|---|---|
| [3D-GRAND: A Million-Scale Dataset for 3D-LLMs with Better Grounding and Less Hallucination](https://doi.org/10.1109/CVPR52734.2025.02747) | CVPR 2025 | [code](https://github.com/3d-grand/3d-pope) |
| [Unveiling the Mist over 3D Vision-Language Understanding: Object-centric Evaluation with Chain-of-Analysis](https://openaccess.thecvf.com/content/CVPR2025/html/Huang_Unveiling_the_Mist_over_3D_Vision-Language_Understanding_Object-centric_Evaluation_with_CVPR_2025_paper.html) | CVPR 2025 | — |
| [ViGiL3D: A Linguistically Diverse Dataset for 3D Visual Grounding](https://doi.org/10.18653/v1/2025.acl-long.1470) | ACL 2025 (Long) | — |
| [CityRefer: Geography-aware 3D Visual Grounding Dataset on City-scale Point Cloud Data](https://doi.org/10.52202/075280-3397) | NeurIPS 2023 (Datasets and Benchmarks) | [code](https://github.com/ATR-DBI/CityRefer) |
| [Toward Explainable 3D Grounded Visual Question Answering: A New Benchmark and Strong Baseline](https://doi.org/10.1109/TCSVT.2022.3229081) | IEEE TCSVT 2023 | — |
| [SUN-Spot: An RGB-D Dataset With Spatial Referring Expressions](https://doi.org/10.1109/iccvw.2019.00236) | ICCV Workshops 2019 (W) | [code](https://github.com/crmauceri/ReferringExpressions) |

</details>

<details><summary><b>Methods</b> (39)</summary>

| Paper | Venue | Type | Code or project |
|---|---|---|---|
| [Affostruction: 3D Affordance Grounding with Generative Reconstruction](https://openaccess.thecvf.com/content/CVPR2026/html/Park_Affostruction_3D_Affordance_Grounding_with_Generative_Reconstruction_CVPR_2026_paper.html) | CVPR 2026 | E2 · Dense fusion | — |
| [HAMMER: Harnessing MLLMs via Cross-Modal Integration for Intention-Driven 3D Affordance Grounding](https://openaccess.thecvf.com/content/CVPR2026/html/Yao_HAMMER_Harnessing_MLLMs_via_Cross-Modal_Integration_for_Intention-Driven_3D_Affordance_CVPR_2026_paper.html) | CVPR 2026 | E7 · Mask token | — |
| [LangRef3DGS: Natural Language-Guided 3D Referential Segmentation from Partial Observations via 3D Gaussian Splatting](https://openaccess.thecvf.com/content/CVPR2026/html/Ye_LangRef3DGS_Natural_Language-Guided_3D_Referential_Segmentation_from_Partial_Observations_via_CVPR_2026_paper.html) | CVPR 2026 | E4 · Open-set pretraining | [code](https://github.com/Tap12345/LangGS) |
| [SceneCOT: Eliciting Grounded Chain-of-Thought Reasoning in 3D Scenes](https://proceedings.iclr.cc/paper_files/paper/2026/hash/05a3d6c357b596f8ea463e1ccfd441d6-Abstract-Conference.html) | ICLR 2026 | E8 · Agentic or RL reasoning | — |
| [GEAL: Generalizable 3D Affordance Learning with Cross-Modal Consistency](https://openaccess.thecvf.com/content/CVPR2025/html/Lu_GEAL_Generalizable_3D_Affordance_Learning_with_Cross-Modal_Consistency_CVPR_2025_paper.html) | CVPR 2025 | E2 · Dense fusion | — |
| [I Speak and You Find: Robust 3D Visual Grounding with Noisy and Ambiguous Speech Inputs](https://arxiv.org/abs/2506.14495) | arXiv ⚠️ | E1 · Proposal and ranking | — |
| [ReferSplat: Referring Segmentation in 3D Gaussian Splatting](https://proceedings.mlr.press/v267/he25h.html) | ICML 2025 | E2 · Dense fusion | [code](https://github.com/heshuting555/ReferSplat) |
| [SeeGround: See and Ground for Zero-Shot Open-Vocabulary 3D Visual Grounding](https://doi.org/10.1109/CVPR52734.2025.00351) | CVPR 2025 | E9 · Training-free composition | [code](https://github.com/iris0329/SeeGround) |
| [Video-3D LLM: Learning Position-Aware Video Representation for 3D Scene Understanding](https://doi.org/10.1109/CVPR52734.2025.00841) | CVPR 2025 | E7 · Mask token | [code](https://github.com/LaVi-Lab/Video-3D-LLM) |
| [3D-GRES: Generalized 3D Referring Expression Segmentation](https://doi.org/10.1145/3664647.3680841) | ACM MM 2024 | E3 · Query-based set prediction | [code](https://github.com/sosppxo/MDIN) |
| [3D-STMN: Dependency-Driven Superpoint-Text Matching Network for End-to-End 3D Referring Expression Segmentation](https://doi.org/10.1609/aaai.v38i6.28408) | AAAI 2024 | E2 · Dense fusion | [code](https://github.com/sosppxo/3D-STMN) |
| [Chat-Scene: Bridging 3D Scene and Large Language Models with Object Identifiers](https://doi.org/10.52202/079017-3620) | NeurIPS 2024 | E6 · Coordinates as text | — |
| [EmbodiedScan: A Holistic Multi-Modal 3D Perception Suite Towards Embodied AI](https://doi.org/10.1109/CVPR52733.2024.01868) | CVPR 2024 | E3 · Query-based set prediction | [code](https://github.com/OpenRobotLab/EmbodiedScan) |
| [Four Ways to Improve Verbo-visual Fusion for Dense 3D Visual Grounding](https://doi.org/10.1007/978-3-031-73116-7_12) | ECCV 2024 | E2 · Dense fusion | [code](https://github.com/ouenal/concretenet) |
| [LangSplat: 3D Language Gaussian Splatting](https://doi.org/10.1109/CVPR52733.2024.01895) | CVPR 2024 | E9 · Training-free composition | [code](https://github.com/minghanqin/LangSplat) |
| [LLM-Grounder: Open-Vocabulary 3D Visual Grounding with Large Language Model as an Agent](https://doi.org/10.1109/ICRA57147.2024.10610443) | ICRA 2024 | E8 · Agentic or RL reasoning | — |
| [ScanReason: Empowering 3D Visual Grounding with Reasoning Capabilities](https://doi.org/10.1007/978-3-031-73242-3_9) | ECCV 2024 | E7 · Mask token | [code](https://github.com/ZCMax/ScanReason) |
| [SceneVerse: Scaling 3D Vision-Language Learning for Grounded Scene Understanding](https://doi.org/10.1007/978-3-031-72673-6_16) | ECCV 2024 | E1 · Proposal and ranking | [code](https://github.com/scene-verse/sceneverse) |
| [VLM-Grounder: A VLM Agent for Zero-Shot 3D Visual Grounding](https://proceedings.mlr.press/v270/xu25c.html) | CoRL 2024 (PMLR 270) | E8 · Agentic or RL reasoning | [code](https://github.com/OpenRobotLab/VLM-Grounder) |
| [3D-LLM: Injecting the 3D World into Large Language Models](https://proceedings.neurips.cc/paper_files/paper/2023/hash/413885e70482b95dcbeeddc1daf39177-Abstract-Conference.html) | NeurIPS 2023 | E6 · Coordinates as text | — |
| [3D-VisTA: Pre-trained Transformer for 3D Vision and Text Alignment](https://doi.org/10.1109/ICCV51070.2023.00272) | ICCV 2023 | E1 · Proposal and ranking | [code](https://github.com/3d-vista/3D-VisTA) |
| [EDA: Explicit Text-Decoupling and Dense Alignment for 3D Visual Grounding](https://doi.org/10.1109/CVPR52729.2023.01843) | CVPR 2023 | E3 · Query-based set prediction | [code](https://github.com/yanmin-wu/EDA) |
| [LERF: Language Embedded Radiance Fields](https://doi.org/10.1109/ICCV51070.2023.01807) | ICCV 2023 | E9 · Training-free composition | [code](https://github.com/kerrj/lerf) |
| [Multi3DRefer: Grounding Text Description to Multiple 3D Objects](https://doi.org/10.1109/ICCV51070.2023.01397) | ICCV 2023 | E1 · Proposal and ranking | [code](https://github.com/3dlg-hcvc/M3DRef-CLIP) |
| [ViewRefer: Grasp the Multi-view Knowledge for 3D Visual Grounding](https://doi.org/10.1109/ICCV51070.2023.01410) | ICCV 2023 | E1 · Proposal and ranking | [code](https://github.com/Ivan-Tang-3D/ViewRefer3D) |
| [3D-SPS: Single-Stage 3D Visual Grounding via Referred Point Progressive Selection](https://doi.org/10.1109/CVPR52688.2022.01596) | CVPR 2022 | E2 · Dense fusion | [code](https://github.com/fjhzhixi/3D-SPS) |
| [3DJCG: A Unified Framework for Joint Dense Captioning and Visual Grounding on 3D Point Clouds](https://doi.org/10.1109/CVPR52688.2022.01597) | CVPR 2022 | E1 · Proposal and ranking | — |
| [Bottom Up Top Down Detection Transformers for Language Grounding in Images and Point Clouds](https://doi.org/10.1007/978-3-031-20059-5_24) | ECCV 2022 | E3 · Query-based set prediction | [code](https://github.com/nickgkan/butd_detr) |
| [D3Net: A Unified Speaker-Listener Architecture for 3D Dense Captioning and Visual Grounding](https://doi.org/10.1007/978-3-031-19824-3_29) | ECCV 2022 | E1 · Proposal and ranking | [code](https://github.com/daveredrum/D3Net) |
| [Language Conditioned Spatial Relation Reasoning for 3D Object Grounding](https://doi.org/10.52202/068431-1492) | NeurIPS 2022 | E1 · Proposal and ranking | [code](https://github.com/cshizhe/vil3dref) |
| [LanguageRefer: Spatial-Language Model for 3D Visual Grounding](https://proceedings.mlr.press/v164/roh22a.html) | CoRL 2021 (PMLR 164, 2022) | E1 · Proposal and ranking | — |
| [Multi-View Transformer for 3D Visual Grounding](https://doi.org/10.1109/CVPR52688.2022.01508) | CVPR 2022 | E1 · Proposal and ranking | [code](https://github.com/sega-hsj/MVT-3DVG) |
| [ScanQA: 3D Question Answering for Spatial Scene Understanding](https://openaccess.thecvf.com/content/CVPR2022/html/Azuma_ScanQA_3D_Question_Answering_for_Spatial_Scene_Understanding_CVPR_2022_paper.html) | CVPR 2022 | E1 · Proposal and ranking | [code](https://github.com/ATR-DBI/ScanQA) |
| [3DVG-Transformer: Relation Modeling for Visual Grounding on Point Clouds](https://doi.org/10.1109/ICCV48922.2021.00292) | ICCV 2021 | E1 · Proposal and ranking | — |
| [InstanceRefer: Cooperative Holistic Understanding for Visual Grounding on Point Clouds through Instance Multi-level Contextual Referring](https://doi.org/10.1109/ICCV48922.2021.00181) | ICCV 2021 | E1 · Proposal and ranking | [code](https://github.com/CurryYuan/InstanceRefer) |
| [Refer-it-in-RGBD: A Bottom-up Approach for 3D Visual Grounding in RGBD Images](https://doi.org/10.1109/CVPR46437.2021.00597) | CVPR 2021 | E2 · Dense fusion | — |
| [SAT: 2D Semantics Assisted Training for 3D Visual Grounding](https://doi.org/10.1109/ICCV48922.2021.00187) | ICCV 2021 | E1 · Proposal and ranking | [code](https://github.com/zyang-ur/SAT) |
| [ReferIt3D: Neural Listeners for Fine-Grained 3D Object Identification in Real-World Scenes](https://doi.org/10.1007/978-3-030-58452-8_25) | ECCV 2020 | E1 · Proposal and ranking | [code](https://referit3d.github.io) |
| [ScanRefer: 3D Object Localization in RGB-D Scans Using Natural Language](https://doi.org/10.1007/978-3-030-58565-5_13) | ECCV 2020 | E1 · Proposal and ranking | [code](https://github.com/daveredrum/ScanRefer) |

</details>

<details><summary><b>Analyses and audits</b> (4)</summary>

| Paper | Venue | Code or project |
|---|---|---|
| [Agreement versus Softmax under Spatial Disambiguation](https://arxiv.org/abs/2610.14210) | arXiv ⚠️ | — |
| [P³-VLM: A Point-based Alternative for Grounded 3D Vision-Language Models](https://neurips.cc/virtual/2026/poster/151816) | NeurIPS 2026 | — |
| [Manipulating the Bounding Box: Multimodal Controlled Backdoor Attacks on 3D Visual Grounding Models](https://doi.org/10.1109/IJCNN64981.2025.11229253) | IJCNN 2025 | — |
| [Seeing is Not Believing: Adversarial Natural Object Optimization for Hard-Label 3D Scene Attacks](https://openaccess.thecvf.com/content/CVPR2025/html/Liu_Seeing_is_Not_Believing_Adversarial_Natural_Object_Optimization_for_Hard-Label_CVPR_2025_paper.html) | CVPR 2025 | — |

</details>

<details><summary><b>Supporting works</b> (1)</summary>

| Paper | Venue | Code or project |
|---|---|---|
| [SpatialRGPT: Grounded Spatial Reasoning in Vision-Language Models](https://proceedings.neurips.cc/paper_files/paper/2024/hash/f38cb4cf9a5eaa92b3cfa481832719c6-Abstract-Conference.html) | NeurIPS 2024 | [code](https://github.com/AnjieCheng/SpatialRGPT) |

</details>

<a id="other-sensors-and-domains"></a>

## 🛰️ Other sensors and domains

**18 records** · 16 methods · 1 dataset or benchmark · 1 supporting work

<details open><summary><b>Datasets and benchmarks</b> (1)</summary>

| Paper | Venue | Code or project |
|---|---|---|
| [RGBT-GroundBench: Visual Grounding Beyond RGB in Complex Real-World Scenarios](https://doi.org/10.1007/978-3-032-37422-6_24) | ECCV 2026 | [code](https://github.com/crazyxiaoxi/RGBT-GroundBench) |

</details>

<details><summary><b>Methods</b> (16)</summary>

| Paper | Venue | Type | Code or project |
|---|---|---|---|
| [CroBIM-U: Uncertainty-Driven Referring Remote Sensing Image Segmentation](https://arxiv.org/abs/2601.03490) | arXiv ⚠️ | E2 · Dense fusion | — |
| [Generalized Medical Phrase Grounding](https://doi.org/10.1109/tmi.2026.3707568) | IEEE TMI 2026 | E3 · Query-based set prediction | [code](https://github.com/aehrc/MedGrounder) |
| [Talk2Sensors: 3D Visual Grounding in Autonomous Driving via Sensor-Adaptive Physical Cue Matching](https://arxiv.org/abs/2608.04568) | arXiv ⚠️ | E3 · Query-based set prediction | — |
| [Talk2Radar: Bridging Natural Language with 4D mmWave Radar for 3D Referring Expression Comprehension](https://doi.org/10.1109/icra55743.2025.11128399) | ICRA 2025 | E2 · Dense fusion | [code](https://github.com/GuanRunwei/Talk2Radar) |
| [Uncertainty-Aware Medical Diagnostic Phrase Identification and Grounding](https://doi.org/10.1109/tpami.2025.3596878) | IEEE TPAMI 2025 | E7 · Mask token | — |
| [GeoChat: Grounded Large Vision-Language Model for Remote Sensing](https://doi.org/10.1109/cvpr52733.2024.02629) | CVPR 2024 | E6 · Coordinates as text | [code](https://github.com/mbzuai-oryx/geochat) |
| [GeoGround: A Unified Large Vision-Language Model for Remote Sensing Visual Grounding](https://arxiv.org/abs/2411.11904) | arXiv ⚠️ | E6 · Coordinates as text | [code](https://github.com/zytx121/GeoGround) |
| [Language-Guided Progressive Attention for Visual Grounding in Remote Sensing Images](https://doi.org/10.1109/TGRS.2024.3423663) | IEEE TGRS 2024 | E2 · Dense fusion | [code](https://github.com/like413/OPT-RSVG) |
| [MAIRA-2: Grounded Radiology Report Generation](https://arxiv.org/abs/2406.04449) | arXiv ⚠️ | E6 · Coordinates as text | [code](https://github.com/microsoft/RadFact) |
| [Rotated Multi-Scale Interaction Network for Referring Remote Sensing Image Segmentation](https://doi.org/10.1109/cvpr52733.2024.02517) | CVPR 2024 | E2 · Dense fusion | [code](https://github.com/Lsan2401/RMSIN) |
| [RRSIS: Referring Remote Sensing Image Segmentation](https://doi.org/10.1109/tgrs.2024.3369720) | IEEE TGRS 2024 | E2 · Dense fusion | [code](https://gitlab.lrz.de/ai4eo/reasoning/rrsis) |
| [WildRefer: 3D Object Localization in Large-Scale Dynamic Scenes with Multi-modal Visual Data and Natural Language](https://doi.org/10.1007/978-3-031-72952-2_26) | ECCV 2024 | E3 · Query-based set prediction | [code](https://github.com/4DVLab/WildRefer) |
| [Medical Phrase Grounding with Region-Phrase Context Contrastive Alignment](https://doi.org/10.1007/978-3-031-43990-2_35) | MICCAI 2023 | E2 · Dense fusion | — |
| [RSVG: Exploring Data and Models for Visual Grounding on Remote Sensing Data](https://doi.org/10.1109/tgrs.2023.3250471) | IEEE TGRS 2023 | E2 · Dense fusion | [code](https://github.com/ZhanYang-nwpu/RSVG-pytorch) |
| [Making the Most of Text Semantics to Improve Biomedical Vision–Language Processing](https://doi.org/10.1007/978-3-031-20059-5_1) | ECCV 2022 | E4 · Open-set pretraining | [code](https://aka.ms/biovil-code) |
| [Visual Grounding in Remote Sensing Images](https://doi.org/10.1145/3503161.3548316) | ACM MM 2022 | E2 · Dense fusion | — |

</details>

<details><summary><b>Supporting works</b> (1)</summary>

| Paper | Venue | Code or project |
|---|---|---|
| [Calibrating Uncertainty Quantification of Multi-Modal LLMs using Grounding](https://arxiv.org/abs/2505.03788) | arXiv ⚠️ | — |

</details>

<a id="cross-cutting-analyses"></a>

## 📎 Cross-cutting analyses

**2 records** · 2 analyses and audits

<details><summary><b>Analyses and audits</b> (2)</summary>

| Paper | Venue | Code or project |
|---|---|---|
| [Quantifying Attention Flow in Transformers](https://doi.org/10.18653/v1/2020.acl-main.385) | ACL 2020 | — |
| [Attention is not Explanation](https://doi.org/10.18653/v1/N19-1357) | NAACL-HLT 2019 | — |

</details>

<a id="reliability-conditions"></a>

## ⚖️ Reliability conditions

Facet G records challenges addressed by a work. A label alone cannot establish that the work measured localisation under that condition. Labels may overlap. Nominal denotes no specific challenge coded. The [alternative full-text coding](data/fulltext_audit/G_sensitivity.csv) is reported separately.

| Label | All records | Methods | Recent peer-reviewed examples |
|---|---:|---:|---|
| Absent target / false premise | 67 | 48 | [Distinguishing semantically similar queries in temporal video grounding via LLM-generated query](https://doi.org/10.1007/s00530-025-02147-z) · [Do Audio-Visual Segmentation Models Truly Segment Sounding Objects?](https://doi.org/10.1609/aaai.v40i8.37542) |
| Ambiguity / distractors | 81 | 59 | [Adaptive Evidential Learning for Temporal-Semantic Robustness in Moment Retrieval](https://doi.org/10.1609/aaai.v40i7.37414) · [Distinguishing semantically similar queries in temporal video grounding via LLM-generated query](https://doi.org/10.1007/s00530-025-02147-z) |
| Multiple targets | 78 | 73 | [Do Audio-Visual Segmentation Models Truly Segment Sounding Objects?](https://doi.org/10.1609/aaai.v40i8.37542) · [Generalized Medical Phrase Grounding](https://doi.org/10.1109/tmi.2026.3707568) |
| Novel categories / compositions | 49 | 42 | [HAMMER: Harnessing MLLMs via Cross-Modal Integration for Intention-Driven 3D Affordance Grounding](https://openaccess.thecvf.com/content/CVPR2026/html/Yao_HAMMER_Harnessing_MLLMs_via_Cross-Modal_Integration_for_Intention-Driven_3D_Affordance_CVPR_2026_paper.html) · [LangRef3DGS: Natural Language-Guided 3D Referential Segmentation from Partial Observations via 3D Gaussian Splatting](https://openaccess.thecvf.com/content/CVPR2026/html/Ye_LangRef3DGS_Natural_Language-Guided_3D_Referential_Segmentation_from_Partial_Observations_via_CVPR_2026_paper.html) |
| Domain / sensor shift | 35 | 27 | [Adaptive Evidential Learning for Temporal-Semantic Robustness in Moment Retrieval](https://doi.org/10.1609/aaai.v40i7.37414) · [Generalized Medical Phrase Grounding](https://doi.org/10.1109/tmi.2026.3707568) |
| Missing modality | 28 | 11 | [Do Audio-Visual Segmentation Models Truly Segment Sounding Objects?](https://doi.org/10.1609/aaai.v40i8.37542) · [Investigating Query-Insensitive Behavior in Spatio-Temporal Video Grounding](https://doi.org/10.18653/2026.findings-emnlp.2423) |
| Degraded / noisy modality | 20 | 12 | [Affostruction: 3D Affordance Grounding with Generative Reconstruction](https://openaccess.thecvf.com/content/CVPR2026/html/Park_Affostruction_3D_Affordance_Grounding_with_Generative_Reconstruction_CVPR_2026_paper.html) · [Distinguishing semantically similar queries in temporal video grounding via LLM-generated query](https://doi.org/10.1007/s00530-025-02147-z) |
| Conflicting modalities | 16 | 6 | [On Robustness and Chain-of-Thought Consistency of RL-Finetuned VLMs](https://proceedings.mlr.press/v306/zhao26am.html) · [AVHBench: A Cross-Modal Hallucination Benchmark for Audio-Visual Large Language Models](https://proceedings.iclr.cc/paper_files/paper/2025/hash/3cc685788a311fa35d8d41df93e288ca-Abstract-Conference.html) |
| Long-horizon drift | 12 | 9 | [Audio-Visual Instance Segmentation](https://doi.org/10.1109/cvpr52734.2025.01265) · [LongVALE: Vision-Audio-Language-Event Benchmark Towards Time-Aware Omni-Modal Perception of Long Videos](https://doi.org/10.1109/cvpr52734.2025.01766) |
| Adversarial | 11 | 2 | [IAG: Input-aware Backdoor Attack on VLM-based Visual Grounding](https://openaccess.thecvf.com/content/CVPR2026/html/Li_IAG_Input-aware_Backdoor_Attack_on_VLM-based_Visual_Grounding_CVPR_2026_paper.html) · [On Robustness and Chain-of-Thought Consistency of RL-Finetuned VLMs](https://proceedings.mlr.press/v306/zhao26am.html) |
| Nominal only | 121 | 88 | [DeepEyes: Incentivizing "Thinking with Images" via Reinforcement Learning](https://proceedings.iclr.cc/paper_files/paper/2026/hash/cdb347d7516d52a9280ea9d6708911f6-Abstract-Conference.html) · [Grounded Chain-of-Thought for Multimodal Large Language Models](https://openaccess.thecvf.com/content/CVPR2026/html/Wu_Grounded_Chain-of-Thought_for_Multimodal_Large_Language_Models_CVPR_2026_paper.html) |

<details><summary><b>Absent target / false premise</b> (67)</summary>

| Paper | Venue | Role |
|---|---|---|
| [Distinguishing semantically similar queries in temporal video grounding via LLM-generated query](https://doi.org/10.1007/s00530-025-02147-z) | Multimedia Systems 2026 (vol. 32, no. 2, art. 98) | Dataset or benchmark |
| [Do Audio-Visual Segmentation Models Truly Segment Sounding Objects?](https://doi.org/10.1609/aaai.v40i8.37542) | AAAI 2026 | Method |
| [Exposing and Evaluating Hallucinations for GUI Grounding](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Exposing_and_Evaluating_Hallucinations_for_GUI_Grounding_CVPR_2026_paper.html) | CVPR 2026 | Dataset or benchmark |
| [Generalized Medical Phrase Grounding](https://doi.org/10.1109/tmi.2026.3707568) | IEEE TMI 2026 | Method |
| [GREx: Generalized Referring Expression Segmentation, Comprehension, and Generation](https://doi.org/10.1007/s11263-026-02729-y) | IJCV 2026 (vol. 134, issue 2) | Method |
| [Investigating Query-Insensitive Behavior in Spatio-Temporal Video Grounding](https://doi.org/10.18653/2026.findings-emnlp.2423) | Findings of EMNLP 2026 | Analysis or audit |
| [Learning to Refuse: Refusal-Aware Reinforcement Fine-Tuning for Hard-Irrelevant Queries in Video Temporal Grounding](https://openaccess.thecvf.com/content/CVPR2026/html/Lee_Learning_to_Refuse_Refusal-Aware_Reinforcement_Fine-Tuning_for_Hard-Irrelevant_Queries_in_CVPR_2026_paper.html) | CVPR 2026 | Method |
| [Multi-Agent Target-Existence Verification and Learned Mask Geometry Refinement: Winning Report of the MeViS-Text Track at the 8th LSVOS Challenge 2026](https://arxiv.org/abs/2608.11458) | arXiv ⚠️ | Method |
| [PROVE: Probabilistic Visual Grounding via Patch-Level Evidence for Vision-Language Models](https://arxiv.org/abs/2610.32440) | arXiv ⚠️ | Method |
| [Rex-Thinker: Grounded Object Referring via Chain-of-Thought Reasoning](https://iclr.cc/virtual/2026/poster/10008562) | ICLR 2026 | Method |
| [SAM 3: Segment Anything with Concepts](https://proceedings.iclr.cc/paper_files/paper/2026/hash/e0982cbc81401df3430ee1ff780dc7a2-Abstract-Conference.html) | ICLR 2026 | Method |
| [Teaching MLLMs to Say No: Generalized Referring Expression Comprehension via Refusal Calibrated GRPO](https://arxiv.org/abs/2608.04698) | arXiv ⚠️ | Method |
| [VIRO: Robust and Efficient Neuro-Symbolic Reasoning with Verification for Referring Expression Comprehension](https://openaccess.thecvf.com/content/CVPR2026/html/Park_VIRO_Robust_and_Efficient_Neuro-Symbolic_Reasoning_with_Verification_for_Referring_CVPR_2026_paper.html) | CVPR 2026 | Method |
| [3D-GRAND: A Million-Scale Dataset for 3D-LLMs with Better Grounding and Less Hallucination](https://doi.org/10.1109/CVPR52734.2025.02747) | CVPR 2025 | Dataset or benchmark |
| [A Critical Assessment of Visual Sound Source Localization Models Including Negative Audio](https://doi.org/10.1109/ICASSP49660.2025.10890384) | ICASSP 2025 | Analysis or audit |
| [Advancing Visual Large Language Model for Multi-granular Versatile Perception](https://openaccess.thecvf.com/content/ICCV2025/html/Xiang_Advancing_Visual_Large_Language_Model_for_Multi-granular_Versatile_Perception_ICCV_2025_paper.html) | ICCV 2025 | Method |
| [Audio-Visual Instance Segmentation](https://doi.org/10.1109/cvpr52734.2025.01265) | CVPR 2025 | Method |
| [AVHBench: A Cross-Modal Hallucination Benchmark for Audio-Visual Large Language Models](https://proceedings.iclr.cc/paper_files/paper/2025/hash/3cc685788a311fa35d8d41df93e288ca-Abstract-Conference.html) | ICLR 2025 | Dataset or benchmark |
| [Counterfactual Segmentation Reasoning: Diagnosing and Mitigating Pixel-Grounding Hallucination](https://arxiv.org/abs/2506.21546) | arXiv ⚠️ | Dataset or benchmark |
| [Crab: A Unified Audio-Visual Scene Understanding Model with Explicit Cooperation](https://doi.org/10.1109/cvpr52734.2025.01752) | CVPR 2025 | Method |
| [DeRIS: Decoupling Perception and Cognition for Enhanced Referring Image Segmentation through Loopback Synergy](https://doi.org/10.1109/ICCV51701.2025.01854) | ICCV 2025 | Method |
| [Detect Anything via Next Point Prediction](https://arxiv.org/abs/2510.12798) | arXiv ⚠️ | Method |
| [Hierarchical Alignment-enhanced Adaptive Grounding Network for Generalized Referring Expression Comprehension](https://doi.org/10.1609/aaai.v39i8.32867) | AAAI 2025 | Method |
| [Interpreting and Editing Vision-Language Representations to Mitigate Hallucinations](https://proceedings.iclr.cc/paper_files/paper/2025/hash/9f14fb9acd243c13c95d4a490d1684ce-Abstract-Conference.html) | ICLR 2025 | Analysis or audit |
| [Learning from Silence and Noise for Visual Sound Source Localization](https://bmvc2025.bmva.org/proceedings/364/) | BMVC 2025 | Method |
| [MeViS: A Multi-Modal Dataset for Referring Motion Expression Video Segmentation](https://doi.org/10.1109/tpami.2025.3600507) | IEEE TPAMI 2025 | Method |
| [Moment of Untruth: Dealing with Negative Queries in Video Moment Retrieval](https://doi.org/10.1109/wacv61041.2025.00521) | WACV 2025 | Method |
| [Qwen2.5-VL Technical Report](https://arxiv.org/abs/2502.13923) | arXiv ⚠️ | Method |
| [Reasoning to Attend: Try to Understand How &lt;SEG&gt; Token Works](https://openaccess.thecvf.com/content/CVPR2025/html/Qian_Reasoning_to_Attend_Try_to_Understand_How_SEG_Token_Works_CVPR_2025_paper.html) | CVPR 2025 | Method |
| [Reducing Hallucinations in Large Vision-Language Models via Latent Space Steering](https://proceedings.iclr.cc/paper_files/paper/2025/hash/b4008025c2182bfe16fcc8566ee14d64-Abstract-Conference.html) | ICLR 2025 | Supporting work |
| [SAM 2: Segment Anything in Images and Videos](https://proceedings.iclr.cc/paper_files/paper/2025/hash/45c1f6a8cbf2da59ebf2c802b4f742cd-Abstract-Conference.html) | ICLR 2025 | Supporting work |
| [SAM2-LOVE: Segment Anything Model 2 in Language-aided Audio-Visual Scenes](https://doi.org/10.1109/cvpr52734.2025.02694) | CVPR 2025 | Method |
| [Seeing Sound, Hearing Sight: Uncovering Modality Bias and Conflict of AI models in Sound Localization](https://proceedings.neurips.cc/paper_files/paper/2025/hash/da47bfaf3f3a8d5bbab0d60c5195dc18-Abstract-Conference.html) | NeurIPS 2025 | Analysis or audit |
| [Text4Seg: Reimagining Image Segmentation as Text Generation](https://proceedings.iclr.cc/paper_files/paper/2025/hash/04d8c25cbf0d5e1b70d64e672ac92637-Abstract-Conference.html) | ICLR 2025 | Method |
| [Towards Omnimodal Expressions and Reasoning in Referring Audio-Visual Segmentation](https://doi.org/10.1109/iccv51701.2025.02096) | ICCV 2025 | Method |
| [Towards Open-Vocabulary Audio-Visual Event Localization](https://doi.org/10.1109/cvpr52734.2025.00783) | CVPR 2025 | Method |
| [TSAM: Temporal SAM Augmented with Multimodal Prompts for Referring Audio-Visual Segmentation](https://doi.org/10.1109/cvpr52734.2025.02230) | CVPR 2025 | Method |
| [Video-3D LLM: Learning Position-Aware Video Representation for 3D Scene Understanding](https://doi.org/10.1109/CVPR52734.2025.00841) | CVPR 2025 | Method |
| [What's Making That Sound Right Now? Video-centric Audio-Visual Localization](https://openaccess.thecvf.com/content/ICCV2025/html/Choi_Whats_Making_That_Sound_Right_Now_Video-centric_Audio-Visual_Localization_ICCV_2025_paper.html) | ICCV 2025 | Dataset or benchmark |
| [3D-GRES: Generalized 3D Referring Expression Segmentation](https://doi.org/10.1145/3664647.3680841) | ACM MM 2024 | Method |
| [Can CLIP Help Sound Source Localization?](https://doi.org/10.1109/wacv57701.2024.00561) | WACV 2024 | Method |
| [Chat-Scene: Bridging 3D Scene and Large Language Models with Object Identifiers](https://doi.org/10.52202/079017-3620) | NeurIPS 2024 | Method |
| [Described Spatial-Temporal Video Detection](https://arxiv.org/abs/2407.05610) | arXiv ⚠️ | Dataset or benchmark |
| [Ferret: Refer and Ground Anything Anywhere at Any Granularity](https://proceedings.iclr.cc/paper_files/paper/2024/hash/fd6613131889a4b656206c50a8bd7790-Abstract-Conference.html) | ICLR 2024 | Method |
| [Generating Enhanced Negatives for Training Language-Based Object Detectors](https://doi.org/10.1109/CVPR52733.2024.01290) | CVPR 2024 | Method |
| [GROUNDHOG: Grounding Large Language Models to Holistic Segmentation](https://openaccess.thecvf.com/content/CVPR2024/html/Zhang_GROUNDHOG_Grounding_Large_Language_Models_to_Holistic_Segmentation_CVPR_2024_paper.html) | CVPR 2024 | Method |
| [GSVA: Generalized Segmentation via Multimodal Large Language Models](https://doi.org/10.1109/CVPR52733.2024.00370) | CVPR 2024 | Method |
| [HallusionBench: An Advanced Diagnostic Suite for Entangled Language Hallucination and Visual Illusion in Large Vision-Language Models](https://doi.org/10.1109/CVPR52733.2024.01363) | CVPR 2024 | Dataset or benchmark |
| [PSALM: Pixelwise SegmentAtion with Large Multi-modal Model](https://doi.org/10.1007/978-3-031-72754-2_5) | ECCV 2024 | Method |
| [Ref-AVS: Refer and Segment Objects in Audio-Visual Scenes](https://doi.org/10.1007/978-3-031-72904-1_12) | ECCV 2024 | Method |
| [SAM4MLLM: Enhance Multi-Modal Large Language Model for Referring Expression Segmentation](https://doi.org/10.1007/978-3-031-73004-7_19) | ECCV 2024 | Method |
| [See Say and Segment: Teaching LMMs to Overcome False Premises](https://openaccess.thecvf.com/content/CVPR2024/html/Wu_See_Say_and_Segment_Teaching_LMMs_to_Overcome_False_Premises_CVPR_2024_paper.html) | CVPR 2024 | Method |
| [SimVG: A Simple Framework for Visual Grounding with Decoupled Multi-modal Fusion](https://proceedings.neurips.cc/paper_files/paper/2024/hash/dc6319dde4fb182b22fb902da9418566-Abstract-Conference.html) | NeurIPS 2024 | Method |
| [VISA: Reasoning Video Object Segmentation via Large Language Models](https://doi.org/10.1007/978-3-031-72633-0_6) | ECCV 2024 | Method |
| [Beyond One-to-One: Rethinking the Referring Image Segmentation](https://doi.org/10.1109/ICCV51070.2023.00376) | ICCV 2023 | Method |
| [Described Object Detection: Liberating Object Detection with Flexible Expressions](https://proceedings.neurips.cc/paper_files/paper/2023/hash/f9fd24fd32eccc14cd3ecd3716a1cbf8-Abstract-Conference.html) | NeurIPS 2023 | Dataset or benchmark |
| [Evaluating Object Hallucination in Large Vision-Language Models](https://doi.org/10.18653/v1/2023.emnlp-main.20) | EMNLP 2023 | Dataset or benchmark |
| [GREC: Generalized Referring Expression Comprehension](https://arxiv.org/abs/2308.16182) | arXiv ⚠️ | Dataset or benchmark |
| [GRES: Generalized Referring Expression Segmentation](https://doi.org/10.1109/CVPR52729.2023.02259) | CVPR 2023 | Method |
| [LERF: Language Embedded Radiance Fields](https://doi.org/10.1109/ICCV51070.2023.01807) | ICCV 2023 | Method |
| [Multi3DRefer: Grounding Text Description to Multiple 3D Objects](https://doi.org/10.1109/ICCV51070.2023.01397) | ICCV 2023 | Method |
| [RefEgo: Referring Expression Comprehension Dataset from First-Person Perception of Ego4D](https://doi.org/10.1109/iccv51070.2023.01396) | ICCV 2023 | Dataset or benchmark |
| [Robust Referring Video Object Segmentation with Cyclic Structural Consensus](https://openaccess.thecvf.com/content/ICCV2023/html/Li_Robust_Referring_Video_Object_Segmentation_with_Cyclic_Structural_Consensus_ICCV_2023_paper.html) | ICCV 2023 | Method |
| [Sound Source Localization is All about Cross-Modal Alignment](https://doi.org/10.1109/iccv51070.2023.00715) | ICCV 2023 | Method |
| [A Closer Look at Weakly-Supervised Audio-Visual Source Localization](https://doi.org/10.52202/068431-2720) | NeurIPS 2022 | Method |
| [Audio-Visual Scene Analysis with Self-Supervised Multisensory Features](https://doi.org/10.1007/978-3-030-01231-1_39) | ECCV 2018 | Method |
| [Object Hallucination in Image Captioning](https://doi.org/10.18653/v1/D18-1437) | EMNLP 2018 | Analysis or audit |

</details>

<details><summary><b>Ambiguity / distractors</b> (81)</summary>

| Paper | Venue | Role |
|---|---|---|
| [Adaptive Evidential Learning for Temporal-Semantic Robustness in Moment Retrieval](https://doi.org/10.1609/aaai.v40i7.37414) | AAAI 2026 | Method |
| [Agreement versus Softmax under Spatial Disambiguation](https://arxiv.org/abs/2610.14210) | arXiv ⚠️ | Analysis or audit |
| [CLUE: Crossmodal disambiguation via Language-vision Understanding with attEntion](https://arxiv.org/abs/2602.08999) | arXiv ⚠️ | Method |
| [Conformal Coverage Guarantees for Any Video Temporal Grounder](https://arxiv.org/abs/2608.07434) | arXiv ⚠️ | Method |
| [CroBIM-U: Uncertainty-Driven Referring Remote Sensing Image Segmentation](https://arxiv.org/abs/2601.03490) | arXiv ⚠️ | Method |
| [Distinguishing semantically similar queries in temporal video grounding via LLM-generated query](https://doi.org/10.1007/s00530-025-02147-z) | Multimedia Systems 2026 (vol. 32, no. 2, art. 98) | Dataset or benchmark |
| [Exposing and Evaluating Hallucinations for GUI Grounding](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Exposing_and_Evaluating_Hallucinations_for_GUI_Grounding_CVPR_2026_paper.html) | CVPR 2026 | Dataset or benchmark |
| [Learning to Refuse: Refusal-Aware Reinforcement Fine-Tuning for Hard-Irrelevant Queries in Video Temporal Grounding](https://openaccess.thecvf.com/content/CVPR2026/html/Lee_Learning_to_Refuse_Refusal-Aware_Reinforcement_Fine-Tuning_for_Hard-Irrelevant_Queries_in_CVPR_2026_paper.html) | CVPR 2026 | Method |
| [LLM-Powered Query Expansion for Enhancing Boundary Prediction in Language-Driven Action Localization](https://doi.org/10.1007/s11263-026-03083-9) | IJCV 2026 | Method |
| [P³-VLM: A Point-based Alternative for Grounded 3D Vision-Language Models](https://neurips.cc/virtual/2026/poster/151816) | NeurIPS 2026 | Analysis or audit |
| [SeqAlign3DVG: A Sequence-Aligned Benchmark and Voxel Reasoning Framework for 3D Visual Grounding](https://arxiv.org/abs/2608.30451) | arXiv ⚠️ | Method |
| [Surrogate Uncertainty for Black-box Visual Grounding](https://arxiv.org/abs/2610.39798) | arXiv ⚠️ | Method |
| [Traceable Evidence Enhanced Visual Grounded Reasoning: Evaluation and Method](https://proceedings.iclr.cc/paper_files/paper/2026/hash/f09ab24aa37ae2664b3d923cdb0319b5-Abstract-Conference.html) | ICLR 2026 | Method |
| [VIRO: Robust and Efficient Neuro-Symbolic Reasoning with Verification for Referring Expression Comprehension](https://openaccess.thecvf.com/content/CVPR2026/html/Park_VIRO_Robust_and_Efficient_Neuro-Symbolic_Reasoning_with_Verification_for_Referring_CVPR_2026_paper.html) | CVPR 2026 | Method |
| [What You Ask is What You Ground: Bridging Question Intent to Temporal Evidence for Grounded VideoQA](https://arxiv.org/abs/2608.15708) | arXiv ⚠️ | Method |
| [When Seeing Is Not Enough: Benchmarking Interactive Visual Grounding in LVLMs](https://doi.org/10.18653/2026.emnlp-main.488) | EMNLP 2026 | Dataset or benchmark |
| [Counterfactual Segmentation Reasoning: Diagnosing and Mitigating Pixel-Grounding Hallucination](https://arxiv.org/abs/2506.21546) | arXiv ⚠️ | Dataset or benchmark |
| [I Speak and You Find: Robust 3D Visual Grounding with Noisy and Ambiguous Speech Inputs](https://arxiv.org/abs/2506.14495) | arXiv ⚠️ | Method |
| [Knowing Your Target: Target-Aware Transformer Makes Better Spatio-Temporal Video Grounding](https://openreview.net/forum?id=WOzffPgVjF) | ICLR 2025 | Method |
| [MeViS: A Multi-Modal Dataset for Referring Motion Expression Video Segmentation](https://doi.org/10.1109/tpami.2025.3600507) | IEEE TPAMI 2025 | Method |
| [ReferSplat: Referring Segmentation in 3D Gaussian Splatting](https://proceedings.mlr.press/v267/he25h.html) | ICML 2025 | Method |
| [Revisiting Referring Expression Comprehension Evaluation in the Era of Large Multimodal Models](https://doi.org/10.1109/CVPRW67362.2025.00056) | CVPR 2025 Workshops (BEAM) (W) | Dataset or benchmark |
| [Robust Audio-Visual Segmentation via Audio-Guided Visual Convergent Alignment](https://openaccess.thecvf.com/content/CVPR2025/html/Liu_Robust_Audio-Visual_Segmentation_via_Audio-Guided_Visual_Convergent_Alignment_CVPR_2025_paper.html) | CVPR 2025 | Method |
| [SeeGround: See and Ground for Zero-Shot Open-Vocabulary 3D Visual Grounding](https://doi.org/10.1109/CVPR52734.2025.00351) | CVPR 2025 | Method |
| [The Devil is in the Spurious Correlations: Boosting Moment Retrieval with Dynamic Learning](https://openaccess.thecvf.com/content/ICCV2025/html/Zhou_The_Devil_is_in_the_Spurious_Correlations_Boosting_Moment_Retrieval_ICCV_2025_paper.html) | ICCV 2025 | Method |
| [Unveiling the Mist over 3D Vision-Language Understanding: Object-centric Evaluation with Chain-of-Analysis](https://openaccess.thecvf.com/content/CVPR2025/html/Huang_Unveiling_the_Mist_over_3D_Vision-Language_Understanding_Object-centric_Evaluation_with_CVPR_2025_paper.html) | CVPR 2025 | Dataset or benchmark |
| [Unveiling Visual Biases in Audio-Visual Localization Benchmarks](https://doi.org/10.1007/978-3-031-93806-1_17) | ECCV 2024 Workshops (AVGenL), LNCS 2025 (W) | Analysis or audit |
| [ViGiL3D: A Linguistically Diverse Dataset for 3D Visual Grounding](https://doi.org/10.18653/v1/2025.acl-long.1470) | ACL 2025 (Long) | Dataset or benchmark |
| [What's Making That Sound Right Now? Video-centric Audio-Visual Localization](https://openaccess.thecvf.com/content/ICCV2025/html/Choi_Whats_Making_That_Sound_Right_Now_Video-centric_Audio-Visual_Localization_ICCV_2025_paper.html) | ICCV 2025 | Dataset or benchmark |
| [3D-GRES: Generalized 3D Referring Expression Segmentation](https://doi.org/10.1145/3664647.3680841) | ACM MM 2024 | Method |
| [3D-STMN: Dependency-Driven Superpoint-Text Matching Network for End-to-End 3D Referring Expression Segmentation](https://doi.org/10.1609/aaai.v38i6.28408) | AAAI 2024 | Method |
| [Chat-Scene: Bridging 3D Scene and Large Language Models with Object Identifiers](https://doi.org/10.52202/079017-3620) | NeurIPS 2024 | Method |
| [Context-Guided Spatio-Temporal Video Grounding](https://openaccess.thecvf.com/content/CVPR2024/html/Gu_Context-Guided_Spatio-Temporal_Video_Grounding_CVPR_2024_paper.html) | CVPR 2024 | Method |
| [CPM: Class-Conditional Prompting Machine for Audio-Visual Segmentation](https://doi.org/10.1007/978-3-031-72684-2_25) | ECCV 2024 | Method |
| [Decoupling Static and Hierarchical Motion Perception for Referring Video Segmentation](https://openaccess.thecvf.com/content/CVPR2024/html/He_Decoupling_Static_and_Hierarchical_Motion_Perception_for_Referring_Video_Segmentation_CVPR_2024_paper.html) | CVPR 2024 | Method |
| [EmbodiedScan: A Holistic Multi-Modal 3D Perception Suite Towards Embodied AI](https://doi.org/10.1109/CVPR52733.2024.01868) | CVPR 2024 | Method |
| [Ferret: Refer and Ground Anything Anywhere at Any Granularity](https://proceedings.iclr.cc/paper_files/paper/2024/hash/fd6613131889a4b656206c50a8bd7790-Abstract-Conference.html) | ICLR 2024 | Method |
| [Four Ways to Improve Verbo-visual Fusion for Dense 3D Visual Grounding](https://doi.org/10.1007/978-3-031-73116-7_12) | ECCV 2024 | Method |
| [LLM-Grounder: Open-Vocabulary 3D Visual Grounding with Large Language Model as an Agent](https://doi.org/10.1109/ICRA57147.2024.10610443) | ICRA 2024 | Method |
| [Mono3DVG: 3D Visual Grounding in Monocular Images](https://doi.org/10.1609/aaai.v38i7.28525) | AAAI 2024 | Method |
| [Personalize Segment Anything Model with One Shot](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4f44e5c82dc7b0ba4472083e5dedb08e-Abstract-Conference.html) | ICLR 2024 | Method |
| [SceneVerse: Scaling 3D Vision-Language Learning for Grounded Scene Understanding](https://doi.org/10.1007/978-3-031-72673-6_16) | ECCV 2024 | Method |
| [Unraveling Instance Associations: A Closer Look for Audio-Visual Segmentation](https://doi.org/10.1109/cvpr52733.2024.02502) | CVPR 2024 | Method |
| [Unveiling and Mitigating Bias in Audio Visual Segmentation](https://doi.org/10.1145/3664647.3680802) | ACM MM 2024 | Method |
| [VLM-Grounder: A VLM Agent for Zero-Shot 3D Visual Grounding](https://proceedings.mlr.press/v270/xu25c.html) | CoRL 2024 (PMLR 270) | Method |
| [3D-VisTA: Pre-trained Transformer for 3D Vision and Text Alignment](https://doi.org/10.1109/ICCV51070.2023.00272) | ICCV 2023 | Method |
| [A Closer Look at Debiased Temporal Sentence Grounding in Videos: Dataset, Metric, and Approach](https://doi.org/10.1145/3565573) | ACM TOMM 2023 | Dataset or benchmark |
| [EDA: Explicit Text-Decoupling and Dense Alignment for 3D Visual Grounding](https://doi.org/10.1109/CVPR52729.2023.01843) | CVPR 2023 | Method |
| [MeViS: A Large-scale Benchmark for Video Segmentation with Motion Expressions](https://doi.org/10.1109/iccv51070.2023.00254) | ICCV 2023 | Method |
| [Multi3DRefer: Grounding Text Description to Multiple 3D Objects](https://doi.org/10.1109/ICCV51070.2023.01397) | ICCV 2023 | Method |
| [RefEgo: Referring Expression Comprehension Dataset from First-Person Perception of Ego4D](https://doi.org/10.1109/iccv51070.2023.01396) | ICCV 2023 | Dataset or benchmark |
| [Segment Anything](https://doi.org/10.1109/ICCV51070.2023.00371) | ICCV 2023 | Supporting work |
| [ViewRefer: Grasp the Multi-view Knowledge for 3D Visual Grounding](https://doi.org/10.1109/ICCV51070.2023.01410) | ICCV 2023 | Method |
| [3D-SPS: Single-Stage 3D Visual Grounding via Referred Point Progressive Selection](https://doi.org/10.1109/CVPR52688.2022.01596) | CVPR 2022 | Method |
| [3DJCG: A Unified Framework for Joint Dense Captioning and Visual Grounding on 3D Point Clouds](https://doi.org/10.1109/CVPR52688.2022.01597) | CVPR 2022 | Method |
| [Bottom Up Top Down Detection Transformers for Language Grounding in Images and Point Clouds](https://doi.org/10.1007/978-3-031-20059-5_24) | ECCV 2022 | Method |
| [D3Net: A Unified Speaker-Listener Architecture for 3D Dense Captioning and Visual Grounding](https://doi.org/10.1007/978-3-031-19824-3_29) | ECCV 2022 | Method |
| [Human-Centric Spatio-Temporal Video Grounding With Visual Transformers](https://doi.org/10.1109/tcsvt.2021.3085907) | IEEE TCSVT 2022 | Method |
| [Language Conditioned Spatial Relation Reasoning for 3D Object Grounding](https://doi.org/10.52202/068431-1492) | NeurIPS 2022 | Method |
| [LanguageRefer: Spatial-Language Model for 3D Visual Grounding](https://proceedings.mlr.press/v164/roh22a.html) | CoRL 2021 (PMLR 164, 2022) | Method |
| [Multi-View Transformer for 3D Visual Grounding](https://doi.org/10.1109/CVPR52688.2022.01508) | CVPR 2022 | Method |
| [Thinking Inside Uncertainty: Interest Moment Perception for Diverse Temporal Grounding](https://doi.org/10.1109/tcsvt.2022.3179314) | IEEE TCSVT 2022 | Method |
| [Video Activity Localisation with Uncertainties in Temporal Boundary](https://www.ecva.net/papers/eccv_2022/papers_ECCV/html/2818_ECCV_2022_paper.php) | ECCV 2022 | Method |
| [3DVG-Transformer: Relation Modeling for Visual Grounding on Point Clouds](https://doi.org/10.1109/ICCV48922.2021.00292) | ICCV 2021 | Method |
| [Giving Commands to a Self-Driving Car: How to Deal with Uncertain Situations?](https://doi.org/10.1016/j.engappai.2021.104257) | Engineering Applications of Artificial Intelligence 2021 | Method |
| [InstanceRefer: Cooperative Holistic Understanding for Visual Grounding on Point Clouds through Instance Multi-level Contextual Referring](https://doi.org/10.1109/ICCV48922.2021.00181) | ICCV 2021 | Method |
| [Positive Sample Propagation along the Audio-Visual Event Line](https://doi.org/10.1109/cvpr46437.2021.00833) | CVPR 2021 | Method |
| [SAT: 2D Semantics Assisted Training for 3D Visual Grounding](https://doi.org/10.1109/ICCV48922.2021.00187) | ICCV 2021 | Method |
| [YouRefIt: Embodied Reference Understanding With Language and Gesture](https://openaccess.thecvf.com/content/ICCV2021/html/Chen_YouRefIt_Embodied_Reference_Understanding_With_Language_and_Gesture_ICCV_2021_paper.html) | ICCV 2021 | Dataset or benchmark |
| [Cops-Ref: A New Dataset and Task on Compositional Referring Expression Comprehension](https://doi.org/10.1109/CVPR42600.2020.01010) | CVPR 2020 | Dataset or benchmark |
| [ReferIt3D: Neural Listeners for Fine-Grained 3D Object Identification in Real-World Scenes](https://doi.org/10.1007/978-3-030-58452-8_25) | ECCV 2020 | Method |
| [ScanRefer: 3D Object Localization in RGB-D Scans Using Natural Language](https://doi.org/10.1007/978-3-030-58565-5_13) | ECCV 2020 | Method |
| [Uncovering Hidden Challenges in Query-Based Video Moment Retrieval](https://doi.org/10.5244/c.34.84) | BMVC 2020 | Analysis or audit |
| [Where Does It Exist: Spatio-Temporal Video Grounding for Multi-Form Sentences](https://doi.org/10.1109/cvpr42600.2020.01068) | CVPR 2020 | Method |
| [Words Aren't Enough, Their Order Matters: On the Robustness of Grounding Visual Referring Expressions](https://doi.org/10.18653/v1/2020.acl-main.586) | ACL 2020 | Analysis or audit |
| [CLEVR-Ref+: Diagnosing Visual Reasoning With Referring Expressions](https://doi.org/10.1109/CVPR.2019.00431) | CVPR 2019 | Dataset or benchmark |
| [SUN-Spot: An RGB-D Dataset With Spatial Referring Expressions](https://doi.org/10.1109/iccvw.2019.00236) | ICCV Workshops 2019 (W) | Dataset or benchmark |
| [Talk2Car: Taking Control of Your Self-Driving Car](https://doi.org/10.18653/v1/d19-1215) | EMNLP-IJCNLP 2019 | Dataset or benchmark |
| [Generation and Comprehension of Unambiguous Object Descriptions](https://doi.org/10.1109/CVPR.2016.9) | CVPR 2016 | Method |
| [Modeling Context in Referring Expressions](https://doi.org/10.1007/978-3-319-46475-6_5) | ECCV 2016 | Method |
| [ReferItGame: Referring to Objects in Photographs of Natural Scenes](https://doi.org/10.3115/v1/D14-1086) | EMNLP 2014 | Dataset or benchmark |

</details>

<details><summary><b>Multiple targets</b> (78)</summary>

| Paper | Venue | Role |
|---|---|---|
| [Do Audio-Visual Segmentation Models Truly Segment Sounding Objects?](https://doi.org/10.1609/aaai.v40i8.37542) | AAAI 2026 | Method |
| [Generalized Medical Phrase Grounding](https://doi.org/10.1109/tmi.2026.3707568) | IEEE TMI 2026 | Method |
| [GREx: Generalized Referring Expression Segmentation, Comprehension, and Generation](https://doi.org/10.1007/s11263-026-02729-y) | IJCV 2026 (vol. 134, issue 2) | Method |
| [Multi-Agent Target-Existence Verification and Learned Mask Geometry Refinement: Winning Report of the MeViS-Text Track at the 8th LSVOS Challenge 2026](https://arxiv.org/abs/2608.11458) | arXiv ⚠️ | Method |
| [PROVE: Probabilistic Visual Grounding via Patch-Level Evidence for Vision-Language Models](https://arxiv.org/abs/2610.32440) | arXiv ⚠️ | Method |
| [R-AVST: Empowering Video-LLMs with Fine-Grained Spatio-Temporal Reasoning in Complex Audio-Visual Scenarios](https://doi.org/10.1609/aaai.v40i9.37704) | AAAI 2026 | Method |
| [Rex-Thinker: Grounded Object Referring via Chain-of-Thought Reasoning](https://iclr.cc/virtual/2026/poster/10008562) | ICLR 2026 | Method |
| [Sa2VA: Marrying SAM2 with MLLM for Dense Grounded Understanding of Images and Videos](https://doi.org/10.1109/TPAMI.2026.3720379) | IEEE TPAMI 2026 | Method |
| [SAM 3: Segment Anything with Concepts](https://proceedings.iclr.cc/paper_files/paper/2026/hash/e0982cbc81401df3430ee1ff780dc7a2-Abstract-Conference.html) | ICLR 2026 | Method |
| [SegCompass: Exploring Interpretable Alignment with Sparse Autoencoders for Enhanced Reasoning Segmentation](https://openaccess.thecvf.com/content/CVPR2026/html/Lu_SegCompass_Exploring_Interpretable_Alignment_with_Sparse_Autoencoders_for_Enhanced_Reasoning_CVPR_2026_paper.html) | CVPR 2026 | Method |
| [Teaching MLLMs to Say No: Generalized Referring Expression Comprehension via Refusal Calibrated GRPO](https://arxiv.org/abs/2608.04698) | arXiv ⚠️ | Method |
| [Advancing Visual Large Language Model for Multi-granular Versatile Perception](https://openaccess.thecvf.com/content/ICCV2025/html/Xiang_Advancing_Visual_Large_Language_Model_for_Multi-granular_Versatile_Perception_ICCV_2025_paper.html) | ICCV 2025 | Method |
| [Audio-Visual Instance Segmentation](https://doi.org/10.1109/cvpr52734.2025.01265) | CVPR 2025 | Method |
| [Audio-Visual Segmentation with Semantics](https://doi.org/10.1007/s11263-024-02261-x) | IJCV 2025 (vol. 133(4), online 2024) | Method |
| [Crab: A Unified Audio-Visual Scene Understanding Model with Explicit Cooperation](https://doi.org/10.1109/cvpr52734.2025.01752) | CVPR 2025 | Method |
| [DeRIS: Decoupling Perception and Cognition for Enhanced Referring Image Segmentation through Loopback Synergy](https://doi.org/10.1109/ICCV51701.2025.01854) | ICCV 2025 | Method |
| [Detect Anything via Next Point Prediction](https://arxiv.org/abs/2510.12798) | arXiv ⚠️ | Method |
| [Hierarchical Alignment-enhanced Adaptive Grounding Network for Generalized Referring Expression Comprehension](https://doi.org/10.1609/aaai.v39i8.32867) | AAAI 2025 | Method |
| [Language Prompt for Autonomous Driving](https://doi.org/10.1609/aaai.v39i8.32902) | AAAI 2025 | Method |
| [MeViS: A Multi-Modal Dataset for Referring Motion Expression Video Segmentation](https://doi.org/10.1109/tpami.2025.3600507) | IEEE TPAMI 2025 | Method |
| [MPG-SAM 2: Adapting SAM 2 with Mask Priors and Global Context for Referring Video Object Segmentation](https://openaccess.thecvf.com/content/ICCV2025/html/Rong_MPG-SAM_2_Adapting_SAM_2_with_Mask_Priors_and_Global_ICCV_2025_paper.html) | ICCV 2025 | Method |
| [POPEN: Preference-Based Optimization and Ensemble for LVLM-Based Reasoning Segmentation](https://openaccess.thecvf.com/content/CVPR2025/html/Zhu_POPEN_Preference-Based_Optimization_and_Ensemble_for_LVLM-Based_Reasoning_Segmentation_CVPR_2025_paper.html) | CVPR 2025 | Method |
| [Qwen2.5-VL Technical Report](https://arxiv.org/abs/2502.13923) | arXiv ⚠️ | Method |
| [SAMWISE: Infusing Wisdom in SAM2 for Text-Driven Video Segmentation](https://openaccess.thecvf.com/content/CVPR2025/html/Cuttano_SAMWISE_Infusing_Wisdom_in_SAM2_for_Text-Driven_Video_Segmentation_CVPR_2025_paper.html) | CVPR 2025 | Method |
| [Seeing Speech and Sound: Distinguishing and Locating Audio Sources in Visual Scenes](https://doi.org/10.1109/cvpr52734.2025.01264) | CVPR 2025 | Method |
| [Talk2Radar: Bridging Natural Language with 4D mmWave Radar for 3D Referring Expression Comprehension](https://doi.org/10.1109/icra55743.2025.11128399) | ICRA 2025 | Method |
| [Text4Seg: Reimagining Image Segmentation as Text Generation](https://proceedings.iclr.cc/paper_files/paper/2025/hash/04d8c25cbf0d5e1b70d64e672ac92637-Abstract-Conference.html) | ICLR 2025 | Method |
| [Towards Omnimodal Expressions and Reasoning in Referring Audio-Visual Segmentation](https://doi.org/10.1109/iccv51701.2025.02096) | ICCV 2025 | Method |
| [Video-3D LLM: Learning Position-Aware Video Representation for 3D Scene Understanding](https://doi.org/10.1109/CVPR52734.2025.00841) | CVPR 2025 | Method |
| [VideoGLaMM: A Large Multimodal Model for Pixel-Level Visual Grounding in Videos](https://doi.org/10.1109/cvpr52734.2025.01773) | CVPR 2025 | Method |
| [ViLLa: Video Reasoning Segmentation with Large Language Model](https://openaccess.thecvf.com/content/ICCV2025/html/Zheng_ViLLa_Video_Reasoning_Segmentation_with_Large_Language_Model_ICCV_2025_paper.html) | ICCV 2025 | Method |
| [What's Making That Sound Right Now? Video-centric Audio-Visual Localization](https://openaccess.thecvf.com/content/ICCV2025/html/Choi_Whats_Making_That_Sound_Right_Now_Video-centric_Audio-Visual_Localization_ICCV_2025_paper.html) | ICCV 2025 | Dataset or benchmark |
| [3D-GRES: Generalized 3D Referring Expression Segmentation](https://doi.org/10.1145/3664647.3680841) | ACM MM 2024 | Method |
| [AVSegFormer: Audio-Visual Segmentation with Transformer](https://doi.org/10.1609/aaai.v38i11.29104) | AAAI 2024 | Method |
| [BAVS: Bootstrapping Audio-Visual Segmentation by Integrating Foundation Knowledge](https://doi.org/10.1109/tmm.2024.3405622) | IEEE TMM 2024 (vol. 26) | Method |
| [Can CLIP Help Sound Source Localization?](https://doi.org/10.1109/wacv57701.2024.00561) | WACV 2024 | Method |
| [Chat-Scene: Bridging 3D Scene and Large Language Models with Object Identifiers](https://doi.org/10.52202/079017-3620) | NeurIPS 2024 | Method |
| [Cooperation Does Matter: Exploring Multi-Order Bilateral Relations for Audio-Visual Segmentation](https://doi.org/10.1109/cvpr52733.2024.02562) | CVPR 2024 | Method |
| [CPM: Class-Conditional Prompting Machine for Audio-Visual Segmentation](https://doi.org/10.1007/978-3-031-72684-2_25) | ECCV 2024 | Method |
| [Decoupling Static and Hierarchical Motion Perception for Referring Video Segmentation](https://openaccess.thecvf.com/content/CVPR2024/html/He_Decoupling_Static_and_Hierarchical_Motion_Perception_for_Referring_Video_Segmentation_CVPR_2024_paper.html) | CVPR 2024 | Method |
| [Described Spatial-Temporal Video Detection](https://arxiv.org/abs/2407.05610) | arXiv ⚠️ | Dataset or benchmark |
| [Generating Enhanced Negatives for Training Language-Based Object Detectors](https://doi.org/10.1109/CVPR52733.2024.01290) | CVPR 2024 | Method |
| [GeoChat: Grounded Large Vision-Language Model for Remote Sensing](https://doi.org/10.1109/cvpr52733.2024.02629) | CVPR 2024 | Method |
| [GLaMM: Pixel Grounding Large Multimodal Model](https://doi.org/10.1109/CVPR52733.2024.01236) | CVPR 2024 | Method |
| [GROUNDHOG: Grounding Large Language Models to Holistic Segmentation](https://openaccess.thecvf.com/content/CVPR2024/html/Zhang_GROUNDHOG_Grounding_Large_Language_Models_to_Holistic_Segmentation_CVPR_2024_paper.html) | CVPR 2024 | Method |
| [GSVA: Generalized Segmentation via Multimodal Large Language Models](https://doi.org/10.1109/CVPR52733.2024.00370) | CVPR 2024 | Method |
| [iKUN: Speak to Trackers without Retraining](https://openaccess.thecvf.com/content/CVPR2024/html/Du_iKUN_Speak_to_Trackers_without_Retraining_CVPR_2024_paper.html) | CVPR 2024 | Method |
| [One Token to Seg Them All: Language Instructed Reasoning Segmentation in Videos](https://proceedings.neurips.cc/paper_files/paper/2024/hash/0cf3e7eefb9d643e93e16ff1d94090a7-Abstract-Conference.html) | NeurIPS 2024 | Method |
| [PixelLM: Pixel Reasoning with Large Multimodal Model](https://doi.org/10.1109/CVPR52733.2024.02491) | CVPR 2024 | Method |
| [PSALM: Pixelwise SegmentAtion with Large Multi-modal Model](https://doi.org/10.1007/978-3-031-72754-2_5) | ECCV 2024 | Method |
| [Ref-AVS: Refer and Segment Objects in Audio-Visual Scenes](https://doi.org/10.1007/978-3-031-72904-1_12) | ECCV 2024 | Method |
| [SAM4MLLM: Enhance Multi-Modal Large Language Model for Referring Expression Segmentation](https://doi.org/10.1007/978-3-031-73004-7_19) | ECCV 2024 | Method |
| [SimVG: A Simple Framework for Visual Grounding with Decoupled Multi-modal Fusion](https://proceedings.neurips.cc/paper_files/paper/2024/hash/dc6319dde4fb182b22fb902da9418566-Abstract-Conference.html) | NeurIPS 2024 | Method |
| [Stepping Stones: A Progressive Training Strategy for Audio-Visual Semantic Segmentation](https://doi.org/10.1007/978-3-031-73464-9_19) | ECCV 2024 | Method |
| [T-Rex2: Towards Generic Object Detection via Text-Visual Prompt Synergy](https://doi.org/10.1007/978-3-031-73414-4_3) | ECCV 2024 | Method |
| [Unraveling Instance Associations: A Closer Look for Audio-Visual Segmentation](https://doi.org/10.1109/cvpr52733.2024.02502) | CVPR 2024 | Method |
| [Unveiling and Mitigating Bias in Audio Visual Segmentation](https://doi.org/10.1145/3664647.3680802) | ACM MM 2024 | Method |
| [VISA: Reasoning Video Object Segmentation via Large Language Models](https://doi.org/10.1007/978-3-031-72633-0_6) | ECCV 2024 | Method |
| [Beyond One-to-One: Rethinking the Referring Image Segmentation](https://doi.org/10.1109/ICCV51070.2023.00376) | ICCV 2023 | Method |
| [CATR: Combinatorial-Dependence Audio-Queried Transformer for Audio-Visual Video Segmentation](https://doi.org/10.1145/3581783.3611724) | ACM MM 2023 | Method |
| [Dense-Localizing Audio-Visual Events in Untrimmed Videos: A Large-Scale Benchmark and Baseline](https://doi.org/10.1109/cvpr52729.2023.02197) | CVPR 2023 | Method |
| [Described Object Detection: Liberating Object Detection with Flexible Expressions](https://proceedings.neurips.cc/paper_files/paper/2023/hash/f9fd24fd32eccc14cd3ecd3716a1cbf8-Abstract-Conference.html) | NeurIPS 2023 | Dataset or benchmark |
| [GREC: Generalized Referring Expression Comprehension](https://arxiv.org/abs/2308.16182) | arXiv ⚠️ | Dataset or benchmark |
| [GRES: Generalized Referring Expression Segmentation](https://doi.org/10.1109/CVPR52729.2023.02259) | CVPR 2023 | Method |
| [Learning Audio-Visual Source Localization via False Negative Aware Contrastive Learning](https://doi.org/10.1109/cvpr52729.2023.00621) | CVPR 2023 | Method |
| [LISA++: An Improved Baseline for Reasoning Segmentation with Large Language Model](https://arxiv.org/abs/2312.17240) | arXiv ⚠️ | Method |
| [MeViS: A Large-scale Benchmark for Video Segmentation with Motion Expressions](https://doi.org/10.1109/iccv51070.2023.00254) | ICCV 2023 | Method |
| [Multi3DRefer: Grounding Text Description to Multiple 3D Objects](https://doi.org/10.1109/ICCV51070.2023.01397) | ICCV 2023 | Method |
| [Multimodal Variational Auto-encoder based Audio-Visual Segmentation](https://doi.org/10.1109/iccv51070.2023.00094) | ICCV 2023 | Method |
| [Referring Multi-Object Tracking](https://doi.org/10.1109/cvpr52729.2023.01406) | CVPR 2023 | Method |
| [Audio–Visual Segmentation](https://doi.org/10.1007/978-3-031-19836-6_22) | ECCV 2022 | Method |
| [Mix and Localize: Localizing Sound Sources in Mixtures](https://doi.org/10.1109/cvpr52688.2022.01023) | CVPR 2022 | Method |
| [Thinking Inside Uncertainty: Interest Moment Perception for Diverse Temporal Grounding](https://doi.org/10.1109/tcsvt.2022.3179314) | IEEE TCSVT 2022 | Method |
| [Detecting Moments and Highlights in Videos via Natural Language Queries](https://proceedings.neurips.cc/paper_files/paper/2021/hash/62e0973455fd26eb03e91d5741a4a3bb-Abstract.html) | NeurIPS 2021 | Method |
| [MDETR - Modulated Detection for End-to-End Multi-Modal Understanding](https://doi.org/10.1109/ICCV48922.2021.00180) | ICCV 2021 | Method |
| [Unified Multisensory Perception: Weakly-Supervised Audio-Visual Video Parsing](https://doi.org/10.1007/978-3-030-58580-8_26) | ECCV 2020 | Method |
| [The Sound of Pixels](https://doi.org/10.1007/978-3-030-01246-5_35) | ECCV 2018 | Method |
| [Flickr30k Entities: Collecting Region-to-Phrase Correspondences for Richer Image-to-Sentence Models](https://doi.org/10.1007/s11263-016-0965-7) | IJCV 2017 (vol. 123(1):74-93); conference version ICCV 2015 | Dataset or benchmark |

</details>

<details><summary><b>Novel categories / compositions</b> (49)</summary>

| Paper | Venue | Role |
|---|---|---|
| [HAMMER: Harnessing MLLMs via Cross-Modal Integration for Intention-Driven 3D Affordance Grounding](https://openaccess.thecvf.com/content/CVPR2026/html/Yao_HAMMER_Harnessing_MLLMs_via_Cross-Modal_Integration_for_Intention-Driven_3D_Affordance_CVPR_2026_paper.html) | CVPR 2026 | Method |
| [HERO: Hierarchical Embedding-Refinement for Open-Vocabulary Temporal Sentence Grounding in Videos](https://arxiv.org/abs/2603.06732) | arXiv ⚠️ | Method |
| [LangRef3DGS: Natural Language-Guided 3D Referential Segmentation from Partial Observations via 3D Gaussian Splatting](https://openaccess.thecvf.com/content/CVPR2026/html/Ye_LangRef3DGS_Natural_Language-Guided_3D_Referential_Segmentation_from_Partial_Observations_via_CVPR_2026_paper.html) | CVPR 2026 | Method |
| [Rex-Thinker: Grounded Object Referring via Chain-of-Thought Reasoning](https://iclr.cc/virtual/2026/poster/10008562) | ICLR 2026 | Method |
| [SAM 3: Segment Anything with Concepts](https://proceedings.iclr.cc/paper_files/paper/2026/hash/e0982cbc81401df3430ee1ff780dc7a2-Abstract-Conference.html) | ICLR 2026 | Method |
| [Advancing Visual Large Language Model for Multi-granular Versatile Perception](https://openaccess.thecvf.com/content/ICCV2025/html/Xiang_Advancing_Visual_Large_Language_Model_for_Multi-granular_Versatile_Perception_ICCV_2025_paper.html) | ICCV 2025 | Method |
| [Crab: A Unified Audio-Visual Scene Understanding Model with Explicit Cooperation](https://doi.org/10.1109/cvpr52734.2025.01752) | CVPR 2025 | Method |
| [Detect Any Sound: Open-Vocabulary Sound Event Detection with Multi-Modal Queries](https://doi.org/10.1145/3746027.3755574) | ACM MM 2025 | Method |
| [GEAL: Generalizable 3D Affordance Learning with Cross-Modal Consistency](https://openaccess.thecvf.com/content/CVPR2025/html/Lu_GEAL_Generalizable_3D_Affordance_Learning_with_Cross-Modal_Consistency_CVPR_2025_paper.html) | CVPR 2025 | Method |
| [Revisiting Referring Expression Comprehension Evaluation in the Era of Large Multimodal Models](https://doi.org/10.1109/CVPRW67362.2025.00056) | CVPR 2025 Workshops (BEAM) (W) | Dataset or benchmark |
| [SAM2-LOVE: Segment Anything Model 2 in Language-aided Audio-Visual Scenes](https://doi.org/10.1109/cvpr52734.2025.02694) | CVPR 2025 | Method |
| [SeeGround: See and Ground for Zero-Shot Open-Vocabulary 3D Visual Grounding](https://doi.org/10.1109/CVPR52734.2025.00351) | CVPR 2025 | Method |
| [Towards Omnimodal Expressions and Reasoning in Referring Audio-Visual Segmentation](https://doi.org/10.1109/iccv51701.2025.02096) | ICCV 2025 | Method |
| [Towards Open-Vocabulary Audio-Visual Event Localization](https://doi.org/10.1109/cvpr52734.2025.00783) | CVPR 2025 | Method |
| [TSAM: Temporal SAM Augmented with Multimodal Prompts for Referring Audio-Visual Segmentation](https://doi.org/10.1109/cvpr52734.2025.02230) | CVPR 2025 | Method |
| [ViGiL3D: A Linguistically Diverse Dataset for 3D Visual Grounding](https://doi.org/10.18653/v1/2025.acl-long.1470) | ACL 2025 (Long) | Dataset or benchmark |
| [Visual-RFT: Visual Reinforcement Fine-Tuning](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_Visual-RFT_Visual_Reinforcement_Fine-Tuning_ICCV_2025_paper.html) | ICCV 2025 | Method |
| [Can CLIP Help Sound Source Localization?](https://doi.org/10.1109/wacv57701.2024.00561) | WACV 2024 | Method |
| [Grounding DINO: Marrying DINO with Grounded Pre-training for Open-Set Object Detection](https://doi.org/10.1007/978-3-031-72970-6_3) | ECCV 2024 | Method |
| [LangSplat: 3D Language Gaussian Splatting](https://doi.org/10.1109/CVPR52733.2024.01895) | CVPR 2024 | Method |
| [LLM-Grounder: Open-Vocabulary 3D Visual Grounding with Large Language Model as an Agent](https://doi.org/10.1109/ICRA57147.2024.10610443) | ICRA 2024 | Method |
| [Matcher: Segment Anything with One Shot Using All-Purpose Feature Matching](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4df9a5e6bad9e64ebcea453e031142bb-Abstract-Conference.html) | ICLR 2024 | Method |
| [Personalize Segment Anything Model with One Shot](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4f44e5c82dc7b0ba4472083e5dedb08e-Abstract-Conference.html) | ICLR 2024 | Method |
| [Prompting Segmentation with Sound Is Generalizable Audio-Visual Source Localizer](https://doi.org/10.1609/aaai.v38i6.28378) | AAAI 2024 | Method |
| [PSALM: Pixelwise SegmentAtion with Large Multi-modal Model](https://doi.org/10.1007/978-3-031-72754-2_5) | ECCV 2024 | Method |
| [Ref-AVS: Refer and Segment Objects in Audio-Visual Scenes](https://doi.org/10.1007/978-3-031-72904-1_12) | ECCV 2024 | Method |
| [T-Rex2: Towards Generic Object Detection via Text-Visual Prompt Synergy](https://doi.org/10.1007/978-3-031-73414-4_3) | ECCV 2024 | Method |
| [Visual In-Context Prompting](https://doi.org/10.1109/CVPR52733.2024.01222) | CVPR 2024 | Method |
| [Contrastive Grouping with Transformer for Referring Image Segmentation](https://doi.org/10.1109/CVPR52729.2023.02257) | CVPR 2023 | Method |
| [Described Object Detection: Liberating Object Detection with Flexible Expressions](https://proceedings.neurips.cc/paper_files/paper/2023/hash/f9fd24fd32eccc14cd3ecd3716a1cbf8-Abstract-Conference.html) | NeurIPS 2023 | Dataset or benchmark |
| [Generalized Decoding for Pixel, Image, and Language](https://doi.org/10.1109/CVPR52729.2023.01451) | CVPR 2023 | Method |
| [Learning Audio-Visual Source Localization via False Negative Aware Contrastive Learning](https://doi.org/10.1109/cvpr52729.2023.00621) | CVPR 2023 | Method |
| [LERF: Language Embedded Radiance Fields](https://doi.org/10.1109/ICCV51070.2023.01807) | ICCV 2023 | Method |
| [Segment Everything Everywhere All at Once](https://proceedings.neurips.cc/paper_files/paper/2023/hash/3ef61f7e4afacf9a2c5b71c726172b86-Abstract-Conference.html) | NeurIPS 2023 | Method |
| [Sound Source Localization is All about Cross-Modal Alignment](https://doi.org/10.1109/iccv51070.2023.00715) | ICCV 2023 | Method |
| [Zero-shot Referring Image Segmentation with Global-Local Context Features](https://doi.org/10.1109/CVPR52729.2023.01864) | CVPR 2023 | Method |
| [A Closer Look at Weakly-Supervised Audio-Visual Source Localization](https://doi.org/10.52202/068431-2720) | NeurIPS 2022 | Method |
| [Exploiting Transformation Invariance and Equivariance for Self-supervised Sound Localisation](https://doi.org/10.1145/3503161.3548317) | ACM MM 2022 | Method |
| [GRIT: General Robust Image Task Benchmark](https://arxiv.org/abs/2204.13653) | arXiv ⚠️ | Dataset or benchmark |
| [Grounded Language-Image Pre-training](https://doi.org/10.1109/CVPR52688.2022.01069) | CVPR 2022 | Method |
| [Localizing Visual Sounds the Easy Way](https://doi.org/10.1007/978-3-031-19836-6_13) | ECCV 2022 | Method |
| [Localizing Visual Sounds the Hard Way](https://doi.org/10.1109/cvpr46437.2021.01659) | CVPR 2021 | Method |
| [MDETR - Modulated Detection for End-to-End Multi-Modal Understanding](https://doi.org/10.1109/ICCV48922.2021.00180) | ICCV 2021 | Method |
| [Cops-Ref: A New Dataset and Task on Compositional Referring Expression Comprehension](https://doi.org/10.1109/CVPR42600.2020.01010) | CVPR 2020 | Dataset or benchmark |
| [Graph-Structured Referring Expression Reasoning in the Wild](https://doi.org/10.1109/CVPR42600.2020.00997) | CVPR 2020 | Method |
| [CLEVR-Ref+: Diagnosing Visual Reasoning With Referring Expressions](https://doi.org/10.1109/CVPR.2019.00431) | CVPR 2019 | Dataset or benchmark |
| [Zero-Shot Grounding of Objects from Natural Language Queries](https://doi.org/10.1109/ICCV.2019.00479) | ICCV 2019 | Method |
| [Object Hallucination in Image Captioning](https://doi.org/10.18653/v1/D18-1437) | EMNLP 2018 | Analysis or audit |
| [TALL: Temporal Activity Localization via Language Query](https://doi.org/10.1109/iccv.2017.563) | ICCV 2017 | Method |

</details>

<details><summary><b>Domain / sensor shift</b> (35)</summary>

| Paper | Venue | Role |
|---|---|---|
| [Adaptive Evidential Learning for Temporal-Semantic Robustness in Moment Retrieval](https://doi.org/10.1609/aaai.v40i7.37414) | AAAI 2026 | Method |
| [Generalized Medical Phrase Grounding](https://doi.org/10.1109/tmi.2026.3707568) | IEEE TMI 2026 | Method |
| [HERO: Hierarchical Embedding-Refinement for Open-Vocabulary Temporal Sentence Grounding in Videos](https://arxiv.org/abs/2603.06732) | arXiv ⚠️ | Method |
| [Sa2VA: Marrying SAM2 with MLLM for Dense Grounded Understanding of Images and Videos](https://doi.org/10.1109/TPAMI.2026.3720379) | IEEE TPAMI 2026 | Method |
| [SegCompass: Exploring Interpretable Alignment with Sparse Autoencoders for Enhanced Reasoning Segmentation](https://openaccess.thecvf.com/content/CVPR2026/html/Lu_SegCompass_Exploring_Interpretable_Alignment_with_Sparse_Autoencoders_for_Enhanced_Reasoning_CVPR_2026_paper.html) | CVPR 2026 | Method |
| [3D-GRAND: A Million-Scale Dataset for 3D-LLMs with Better Grounding and Less Hallucination](https://doi.org/10.1109/CVPR52734.2025.02747) | CVPR 2025 | Dataset or benchmark |
| [Detect Any Sound: Open-Vocabulary Sound Event Detection with Multi-Modal Queries](https://doi.org/10.1145/3746027.3755574) | ACM MM 2025 | Method |
| [Language-based Audio Moment Retrieval](https://doi.org/10.1109/icassp49660.2025.10890873) | ICASSP 2025 | Method |
| [Moment of Untruth: Dealing with Negative Queries in Video Moment Retrieval](https://doi.org/10.1109/wacv61041.2025.00521) | WACV 2025 | Method |
| [Seg-Zero: Reasoning-Chain Guided Segmentation via Cognitive Reinforcement](https://arxiv.org/abs/2503.06520) | arXiv ⚠️ | Method |
| [SegLLM: Multi-round Reasoning Segmentation with Large Language Models](https://proceedings.iclr.cc/paper_files/paper/2025/hash/8e125fb53198f2143716d969584d0a28-Abstract-Conference.html) | ICLR 2025 | Method |
| [The Devil is in the Spurious Correlations: Boosting Moment Retrieval with Dynamic Learning](https://openaccess.thecvf.com/content/ICCV2025/html/Zhou_The_Devil_is_in_the_Spurious_Correlations_Boosting_Moment_Retrieval_ICCV_2025_paper.html) | ICCV 2025 | Method |
| [Time-R1: Post-Training Large Vision Language Model for Temporal Video Grounding](https://doi.org/10.52202/085713-2793) | NeurIPS 2025 | Method |
| [VLM-R1: A Stable and Generalizable R1-style Large Vision-Language Model](https://arxiv.org/abs/2504.07615) | arXiv ⚠️ | Method |
| [Beyond Uncertainty: Evidential Deep Learning for Robust Video Temporal Grounding](https://arxiv.org/abs/2408.16272) | arXiv ⚠️ | Method |
| [One Token to Seg Them All: Language Instructed Reasoning Segmentation in Videos](https://proceedings.neurips.cc/paper_files/paper/2024/hash/0cf3e7eefb9d643e93e16ff1d94090a7-Abstract-Conference.html) | NeurIPS 2024 | Method |
| [Prompting Segmentation with Sound Is Generalizable Audio-Visual Source Localizer](https://doi.org/10.1609/aaai.v38i6.28378) | AAAI 2024 | Method |
| [R2-Bench: Benchmarking the Robustness of Referring Perception Models Under Perturbations](https://doi.org/10.1007/978-3-031-72673-6_12) | ECCV 2024 | Dataset or benchmark |
| [SceneVerse: Scaling 3D Vision-Language Learning for Grounded Scene Understanding](https://doi.org/10.1007/978-3-031-72673-6_16) | ECCV 2024 | Method |
| [Unveiling Parts Beyond Objects: Towards Finer-Granularity Referring Expression Segmentation](https://doi.org/10.1109/CVPR52733.2024.01235) | CVPR 2024 | Method |
| [A Closer Look at Debiased Temporal Sentence Grounding in Videos: Dataset, Metric, and Approach](https://doi.org/10.1145/3565573) | ACM TOMM 2023 | Dataset or benchmark |
| [Learning Audio-Visual Source Localization via False Negative Aware Contrastive Learning](https://doi.org/10.1109/cvpr52729.2023.00621) | CVPR 2023 | Method |
| [MomentDiff: Generative Video Moment Retrieval from Random to Real](https://proceedings.neurips.cc/paper_files/paper/2023/hash/d01bda31bbcd780774ff15b534e03c40-Abstract-Conference.html) | NeurIPS 2023 | Method |
| [PolyFormer: Referring Image Segmentation as Sequential Polygon Generation](https://doi.org/10.1109/CVPR52729.2023.01789) | CVPR 2023 | Method |
| [SegGPT: Towards Segmenting Everything In Context](https://doi.org/10.1109/ICCV51070.2023.00110) | ICCV 2023 | Method |
| [Segment Anything](https://doi.org/10.1109/ICCV51070.2023.00371) | ICCV 2023 | Supporting work |
| [UniVTG: Towards Unified Video-Language Temporal Grounding](https://doi.org/10.1109/iccv51070.2023.00262) | ICCV 2023 | Method |
| [GRIT: General Robust Image Task Benchmark](https://arxiv.org/abs/2204.13653) | arXiv ⚠️ | Dataset or benchmark |
| [Grounded Language-Image Pre-training](https://doi.org/10.1109/CVPR52688.2022.01069) | CVPR 2022 | Method |
| [Localizing Visual Sounds the Easy Way](https://doi.org/10.1007/978-3-031-19836-6_13) | ECCV 2022 | Method |
| [ReCLIP: A Strong Zero-Shot Baseline for Referring Expression Comprehension](https://doi.org/10.18653/v1/2022.acl-long.357) | ACL 2022 | Method |
| [A Closer Look at Temporal Sentence Grounding in Videos: Dataset and Metric](https://doi.org/10.1145/3475723.3484247) | ACM MM 2021 Workshop (HUMA) (W) | Analysis or audit |
| [Uncovering Hidden Challenges in Query-Based Video Moment Retrieval](https://doi.org/10.5244/c.34.84) | BMVC 2020 | Analysis or audit |
| [URVOS: Unified Referring Video Object Segmentation Network with a Large-Scale Benchmark](https://doi.org/10.1007/978-3-030-58555-6_13) | ECCV 2020 | Method |
| [SUN-Spot: An RGB-D Dataset With Spatial Referring Expressions](https://doi.org/10.1109/iccvw.2019.00236) | ICCV Workshops 2019 (W) | Dataset or benchmark |

</details>

<details><summary><b>Missing modality</b> (28)</summary>

| Paper | Venue | Role |
|---|---|---|
| [ANCHOR: Audio-Visually Grounded Chain-of-Thought Reasoning Benchmark](https://arxiv.org/abs/2610.22964) | arXiv ⚠️ | Dataset or benchmark |
| [AVTrace: Diagnosing Audio-Visual Temporal Reasoning in Omni Models](https://arxiv.org/abs/2609.19991) | arXiv ⚠️ | Dataset or benchmark |
| [Both-or-Neither: Counterfactual Joint-Evidence Auditing for Reliable Audio-Visual Event Localization](https://doi.org/10.1145/3840475.3841438) | Proceedings of the 1st International Workshop on Joint Audio-Video Comprehension and Generation (ACM MM 2026 Workshop) (W) | Analysis or audit |
| [Do Audio-Visual Segmentation Models Truly Segment Sounding Objects?](https://doi.org/10.1609/aaai.v40i8.37542) | AAAI 2026 | Method |
| [Investigating Query-Insensitive Behavior in Spatio-Temporal Video Grounding](https://doi.org/10.18653/2026.findings-emnlp.2423) | Findings of EMNLP 2026 | Analysis or audit |
| [MVGGT: Multimodal Visual Geometry Grounded Transformer for Multiview 3D Referring Expression Segmentation](https://openaccess.thecvf.com/content/CVPR2026/html/Wu_MVGGT_Multimodal_Visual_Geometry_Grounded_Transformer_for_Multiview_3D_Referring_CVPR_2026_paper.html) | CVPR 2026 | Method |
| [RGBT-GroundBench: Visual Grounding Beyond RGB in Complex Real-World Scenarios](https://doi.org/10.1007/978-3-032-37422-6_24) | ECCV 2026 | Dataset or benchmark |
| [Talk2Sensors: 3D Visual Grounding in Autonomous Driving via Sensor-Adaptive Physical Cue Matching](https://arxiv.org/abs/2608.04568) | arXiv ⚠️ | Method |
| [Towards Unified Vision-Language Models with Incomplete Multi-Modal Inputs](https://doi.org/10.1609/aaai.v40i5.37387) | AAAI 2026 | Method |
| [A Critical Assessment of Visual Sound Source Localization Models Including Negative Audio](https://doi.org/10.1109/ICASSP49660.2025.10890384) | ICASSP 2025 | Analysis or audit |
| [Audio Does Matter: Importance-Aware Multi-Granularity Fusion for Video Moment Retrieval](https://doi.org/10.1145/3746027.3754982) | ACM MM 2025 | Method |
| [AVTrustBench: Assessing and Enhancing Reliability and Robustness in Audio-Visual LLMs](https://doi.org/10.1109/ICCV51701.2025.00156) | ICCV 2025 | Dataset or benchmark |
| [LongVALE: Vision-Audio-Language-Event Benchmark Towards Time-Aware Omni-Modal Perception of Long Videos](https://doi.org/10.1109/cvpr52734.2025.01766) | CVPR 2025 | Method |
| [MissRAG: Addressing the Missing Modality Challenge in Multimodal Large Language Models](https://doi.org/10.1109/ICCV51701.2025.00308) | ICCV 2025 | Supporting work |
| [Seeing Sound, Hearing Sight: Uncovering Modality Bias and Conflict of AI models in Sound Localization](https://proceedings.neurips.cc/paper_files/paper/2025/hash/da47bfaf3f3a8d5bbab0d60c5195dc18-Abstract-Conference.html) | NeurIPS 2025 | Analysis or audit |
| [Unveiling Visual Biases in Audio-Visual Localization Benchmarks](https://doi.org/10.1007/978-3-031-93806-1_17) | ECCV 2024 Workshops (AVGenL), LNCS 2025 (W) | Analysis or audit |
| [Watch and Listen: Understanding Audio-Visual-Speech Moments with Multimodal LLM](https://doi.org/10.52202/085713-4307) | NeurIPS 2025 | Method |
| [CATR: Combinatorial-Dependence Audio-Queried Transformer for Audio-Visual Video Segmentation](https://doi.org/10.1145/3581783.3611724) | ACM MM 2023 | Method |
| [Dense-Localizing Audio-Visual Events in Untrimmed Videos: A Large-Scale Benchmark and Baseline](https://doi.org/10.1109/cvpr52729.2023.02197) | CVPR 2023 | Method |
| [MM-SHAP: A Performance-agnostic Metric for Measuring Multimodal Contributions in Vision and Language Models &amp; Tasks](https://doi.org/10.18653/v1/2023.acl-long.223) | ACL 2023 | Analysis or audit |
| [Multimodal Prompting with Missing Modalities for Visual Recognition](https://doi.org/10.1109/CVPR52729.2023.01435) | CVPR 2023 | Analysis or audit |
| [A Closer Look at Weakly-Supervised Audio-Visual Source Localization](https://doi.org/10.52202/068431-2720) | NeurIPS 2022 | Method |
| [Are Multimodal Transformers Robust to Missing Modality?](https://doi.org/10.1109/CVPR52688.2022.01764) | CVPR 2022 | Analysis or audit |
| [SMIL: Multimodal Learning with Severely Missing Modality](https://doi.org/10.1609/aaai.v35i3.16330) | AAAI 2021 | Analysis or audit |
| [Vision-and-Language or Vision-for-Language? On Cross-Modal Influence in Multimodal Transformers](https://doi.org/10.18653/v1/2021.emnlp-main.775) | EMNLP 2021 | Analysis or audit |
| [YouRefIt: Embodied Reference Understanding With Language and Gesture](https://openaccess.thecvf.com/content/ICCV2021/html/Chen_YouRefIt_Embodied_Reference_Understanding_With_Language_and_Gesture_ICCV_2021_paper.html) | ICCV 2021 | Dataset or benchmark |
| [Audio-Visual Event Localization in Unconstrained Videos](https://doi.org/10.1007/978-3-030-01216-8_16) | ECCV 2018 | Method |
| [Visual Referring Expression Recognition: What Do Systems Actually Learn?](https://doi.org/10.18653/v1/N18-2123) | NAACL-HLT 2018 (short) | Analysis or audit |

</details>

<details><summary><b>Degraded / noisy modality</b> (20)</summary>

| Paper | Venue | Role |
|---|---|---|
| [Affostruction: 3D Affordance Grounding with Generative Reconstruction](https://openaccess.thecvf.com/content/CVPR2026/html/Park_Affostruction_3D_Affordance_Grounding_with_Generative_Reconstruction_CVPR_2026_paper.html) | CVPR 2026 | Method |
| [AVTrace: Diagnosing Audio-Visual Temporal Reasoning in Omni Models](https://arxiv.org/abs/2609.19991) | arXiv ⚠️ | Dataset or benchmark |
| [Distinguishing semantically similar queries in temporal video grounding via LLM-generated query](https://doi.org/10.1007/s00530-025-02147-z) | Multimedia Systems 2026 (vol. 32, no. 2, art. 98) | Dataset or benchmark |
| [Do Audio-Visual Segmentation Models Truly Segment Sounding Objects?](https://doi.org/10.1609/aaai.v40i8.37542) | AAAI 2026 | Method |
| [HAMMER: Harnessing MLLMs via Cross-Modal Integration for Intention-Driven 3D Affordance Grounding](https://openaccess.thecvf.com/content/CVPR2026/html/Yao_HAMMER_Harnessing_MLLMs_via_Cross-Modal_Integration_for_Intention-Driven_3D_Affordance_CVPR_2026_paper.html) | CVPR 2026 | Method |
| [Knowledge-Preserved Model Tuning in Null-Space for Robust Spatio-Temporal Video Grounding](https://doi.org/10.1109/ICME66108.2026.11791562) | ICME 2026 | Method |
| [LangRef3DGS: Natural Language-Guided 3D Referential Segmentation from Partial Observations via 3D Gaussian Splatting](https://openaccess.thecvf.com/content/CVPR2026/html/Ye_LangRef3DGS_Natural_Language-Guided_3D_Referential_Segmentation_from_Partial_Observations_via_CVPR_2026_paper.html) | CVPR 2026 | Method |
| [MVGGT: Multimodal Visual Geometry Grounded Transformer for Multiview 3D Referring Expression Segmentation](https://openaccess.thecvf.com/content/CVPR2026/html/Wu_MVGGT_Multimodal_Visual_Geometry_Grounded_Transformer_for_Multiview_3D_Referring_CVPR_2026_paper.html) | CVPR 2026 | Method |
| [RGBT-GroundBench: Visual Grounding Beyond RGB in Complex Real-World Scenarios](https://doi.org/10.1007/978-3-032-37422-6_24) | ECCV 2026 | Dataset or benchmark |
| [Audio Does Matter: Importance-Aware Multi-Granularity Fusion for Video Moment Retrieval](https://doi.org/10.1145/3746027.3754982) | ACM MM 2025 | Method |
| [GEAL: Generalizable 3D Affordance Learning with Cross-Modal Consistency](https://openaccess.thecvf.com/content/CVPR2025/html/Lu_GEAL_Generalizable_3D_Affordance_Learning_with_Cross-Modal_Consistency_CVPR_2025_paper.html) | CVPR 2025 | Method |
| [I Speak and You Find: Robust 3D Visual Grounding with Noisy and Ambiguous Speech Inputs](https://arxiv.org/abs/2506.14495) | arXiv ⚠️ | Method |
| [On the Consistency of Video Large Language Models in Temporal Comprehension](https://openaccess.thecvf.com/content/CVPR2025/html/Jung_On_the_Consistency_of_Video_Large_Language_Models_in_Temporal_CVPR_2025_paper.html) | CVPR 2025 | Analysis or audit |
| [BAVS: Bootstrapping Audio-Visual Segmentation by Integrating Foundation Knowledge](https://doi.org/10.1109/tmm.2024.3405622) | IEEE TMM 2024 (vol. 26) | Method |
| [Beyond Uncertainty: Evidential Deep Learning for Robust Video Temporal Grounding](https://arxiv.org/abs/2408.16272) | arXiv ⚠️ | Method |
| [R2-Bench: Benchmarking the Robustness of Referring Perception Models Under Perturbations](https://doi.org/10.1007/978-3-031-72673-6_12) | ECCV 2024 | Dataset or benchmark |
| [GRIT: General Robust Image Task Benchmark](https://arxiv.org/abs/2204.13653) | arXiv ⚠️ | Dataset or benchmark |
| [Robustness Analysis of Video-Language Models Against Visual and Language Perturbations](https://doi.org/10.52202/068431-2493) | NeurIPS 2022 Datasets and Benchmarks | Dataset or benchmark |
| [Refer-it-in-RGBD: A Bottom-up Approach for 3D Visual Grounding in RGBD Images](https://doi.org/10.1109/CVPR46437.2021.00597) | CVPR 2021 | Method |
| [Visual Referring Expression Recognition: What Do Systems Actually Learn?](https://doi.org/10.18653/v1/N18-2123) | NAACL-HLT 2018 (short) | Analysis or audit |

</details>

<details><summary><b>Conflicting modalities</b> (16)</summary>

| Paper | Venue | Role |
|---|---|---|
| [AVID: A Benchmark for Omni-Modal Audio-Visual Inconsistency Understanding via Agent-Driven Construction](https://arxiv.org/abs/2604.13593) | arXiv ⚠️ | Dataset or benchmark |
| [Both-or-Neither: Counterfactual Joint-Evidence Auditing for Reliable Audio-Visual Event Localization](https://doi.org/10.1145/3840475.3841438) | Proceedings of the 1st International Workshop on Joint Audio-Video Comprehension and Generation (ACM MM 2026 Workshop) (W) | Analysis or audit |
| [On Robustness and Chain-of-Thought Consistency of RL-Finetuned VLMs](https://proceedings.mlr.press/v306/zhao26am.html) | ICML 2026 (PMLR 306) | Analysis or audit |
| [AVHBench: A Cross-Modal Hallucination Benchmark for Audio-Visual Large Language Models](https://proceedings.iclr.cc/paper_files/paper/2025/hash/3cc685788a311fa35d8d41df93e288ca-Abstract-Conference.html) | ICLR 2025 | Dataset or benchmark |
| [AVTrustBench: Assessing and Enhancing Reliability and Robustness in Audio-Visual LLMs](https://doi.org/10.1109/ICCV51701.2025.00156) | ICCV 2025 | Dataset or benchmark |
| [Robust Multimodal Large Language Models Against Modality Conflict](https://proceedings.mlr.press/v267/zhang25dq.html) | ICML 2025 (PMLR 267) | Supporting work |
| [Seeing Sound, Hearing Sight: Uncovering Modality Bias and Conflict of AI models in Sound Localization](https://proceedings.neurips.cc/paper_files/paper/2025/hash/da47bfaf3f3a8d5bbab0d60c5195dc18-Abstract-Conference.html) | NeurIPS 2025 | Analysis or audit |
| [Seeing Speech and Sound: Distinguishing and Locating Audio Sources in Visual Scenes](https://doi.org/10.1109/cvpr52734.2025.01264) | CVPR 2025 | Method |
| [Words or Vision: Do Vision-Language Models Have Blind Faith in Text?](https://doi.org/10.1109/CVPR52734.2025.00366) | CVPR 2025 | Analysis or audit |
| [BAVS: Bootstrapping Audio-Visual Segmentation by Integrating Foundation Knowledge](https://doi.org/10.1109/tmm.2024.3405622) | IEEE TMM 2024 (vol. 26) | Method |
| [HallusionBench: An Advanced Diagnostic Suite for Entangled Language Hallucination and Visual Illusion in Large Vision-Language Models](https://doi.org/10.1109/CVPR52733.2024.01363) | CVPR 2024 | Dataset or benchmark |
| [MEERKAT: Audio-Visual Large Language Model for Grounding in Space and Time](https://doi.org/10.1007/978-3-031-73039-9_4) | ECCV 2024 | Method |
| [Unveiling and Mitigating Bias in Audio Visual Segmentation](https://doi.org/10.1145/3664647.3680802) | ACM MM 2024 | Method |
| [Unveiling Typographic Deceptions: Insights of the Typographic Vulnerability in Large Vision-Language Models](https://doi.org/10.1007/978-3-031-73202-7_11) | ECCV 2024 | Dataset or benchmark |
| [Unified Multisensory Perception: Weakly-Supervised Audio-Visual Video Parsing](https://doi.org/10.1007/978-3-030-58580-8_26) | ECCV 2020 | Method |
| [Objects that Sound](https://doi.org/10.1007/978-3-030-01246-5_27) | ECCV 2018 | Method |

</details>

<details><summary><b>Long-horizon drift</b> (12)</summary>

| Paper | Venue | Role |
|---|---|---|
| [Audio-Visual Instance Segmentation](https://doi.org/10.1109/cvpr52734.2025.01265) | CVPR 2025 | Method |
| [LongVALE: Vision-Audio-Language-Event Benchmark Towards Time-Aware Omni-Modal Perception of Long Videos](https://doi.org/10.1109/cvpr52734.2025.01766) | CVPR 2025 | Method |
| [SAM 2: Segment Anything in Images and Videos](https://proceedings.iclr.cc/paper_files/paper/2025/hash/45c1f6a8cbf2da59ebf2c802b4f742cd-Abstract-Conference.html) | ICLR 2025 | Supporting work |
| [SAMWISE: Infusing Wisdom in SAM2 for Text-Driven Video Segmentation](https://openaccess.thecvf.com/content/CVPR2025/html/Cuttano_SAMWISE_Infusing_Wisdom_in_SAM2_for_Text-Driven_Video_Segmentation_CVPR_2025_paper.html) | CVPR 2025 | Method |
| [SegLLM: Multi-round Reasoning Segmentation with Large Language Models](https://proceedings.iclr.cc/paper_files/paper/2025/hash/8e125fb53198f2143716d969584d0a28-Abstract-Conference.html) | ICLR 2025 | Method |
| [ViLLa: Video Reasoning Segmentation with Large Language Model](https://openaccess.thecvf.com/content/ICCV2025/html/Zheng_ViLLa_Video_Reasoning_Segmentation_with_Large_Language_Model_ICCV_2025_paper.html) | ICCV 2025 | Method |
| [When Thinking Drifts: Evidential Grounding for Robust Video Reasoning](https://proceedings.neurips.cc/paper_files/paper/2025/hash/788f0d336eeddf698c8d527b1794fca4-Abstract-Conference.html) | NeurIPS 2025 | Supporting work |
| [SnAG: Scalable and Accurate Video Grounding](https://openaccess.thecvf.com/content/CVPR2024/html/Mu_SnAG_Scalable_and_Accurate_Video_Grounding_CVPR_2024_paper.html) | CVPR 2024 | Method |
| [TimeChat: A Time-sensitive Multimodal Large Language Model for Long Video Understanding](https://doi.org/10.1109/cvpr52733.2024.01357) | CVPR 2024 | Method |
| [OnlineRefer: A Simple Online Baseline for Referring Video Object Segmentation](https://openaccess.thecvf.com/content/ICCV2023/html/Wu_OnlineRefer_A_Simple_Online_Baseline_for_Referring_Video_Object_Segmentation_ICCV_2023_paper.html) | ICCV 2023 | Method |
| [Ego4D: Around the World in 3,000 Hours of Egocentric Video](https://doi.org/10.1109/cvpr52688.2022.01842) | CVPR 2022 | Dataset or benchmark |
| [URVOS: Unified Referring Video Object Segmentation Network with a Large-Scale Benchmark](https://doi.org/10.1007/978-3-030-58555-6_13) | ECCV 2020 | Method |

</details>

<details><summary><b>Adversarial</b> (11)</summary>

| Paper | Venue | Role |
|---|---|---|
| [IAG: Input-aware Backdoor Attack on VLM-based Visual Grounding](https://openaccess.thecvf.com/content/CVPR2026/html/Li_IAG_Input-aware_Backdoor_Attack_on_VLM-based_Visual_Grounding_CVPR_2026_paper.html) | CVPR 2026 | Method |
| [On Robustness and Chain-of-Thought Consistency of RL-Finetuned VLMs](https://proceedings.mlr.press/v306/zhao26am.html) | ICML 2026 (PMLR 306) | Analysis or audit |
| [AVTrustBench: Assessing and Enhancing Reliability and Robustness in Audio-Visual LLMs](https://doi.org/10.1109/ICCV51701.2025.00156) | ICCV 2025 | Dataset or benchmark |
| [Manipulating the Bounding Box: Multimodal Controlled Backdoor Attacks on 3D Visual Grounding Models](https://doi.org/10.1109/IJCNN64981.2025.11229253) | IJCNN 2025 | Analysis or audit |
| [Seeing is Not Believing: Adversarial Natural Object Optimization for Hard-Label 3D Scene Attacks](https://openaccess.thecvf.com/content/CVPR2025/html/Liu_Seeing_is_Not_Believing_Adversarial_Natural_Object_Optimization_for_Hard-Label_CVPR_2025_paper.html) | CVPR 2025 | Analysis or audit |
| [Adversarial Robustness for Visual Grounding of Multimodal Large Language Models](https://arxiv.org/abs/2405.09981) | ICLR 2024 Workshop on Reliable and Responsible Foundation Models (arXiv) (W) | Method |
| [Unveiling Typographic Deceptions: Insights of the Typographic Vulnerability in Large Vision-Language Models](https://doi.org/10.1007/978-3-031-73202-7_11) | ECCV 2024 | Dataset or benchmark |
| [Can Audio-Visual Integration Strengthen Robustness Under Multimodal Attacks?](https://openaccess.thecvf.com/content/CVPR2021/html/Tian_Can_Audio-Visual_Integration_Strengthen_Robustness_Under_Multimodal_Attacks_CVPR_2021_paper.html) | CVPR 2021 | Analysis or audit |
| [SNEAK: Synonymous Sentences-Aware Adversarial Attack on Natural Language Video Localization](https://arxiv.org/abs/2112.04154) | arXiv ⚠️ | Analysis or audit |
| [Words Aren't Enough, Their Order Matters: On the Robustness of Grounding Visual Referring Expressions](https://doi.org/10.18653/v1/2020.acl-main.586) | ACL 2020 | Analysis or audit |
| [Fooling Vision and Language Models Despite Localization and Attention Mechanism](https://doi.org/10.1109/CVPR.2018.00520) | CVPR 2018 | Analysis or audit |

</details>

<a id="verification-mechanisms"></a>

## ✔️ Output checks and evidence

Facet H covers distinct forms of support. Of 274 methods, **213** have no coded mechanism and **61** have at least one. Among the latter, **13** expose traceable evidence alone. **16** use at least one explicit check from the cycle, temporal or cross-view, self-verification and external-verifier categories.

An uncertainty estimate alone gives no guarantee of calibration. The [event register](data/calibration_events.csv) distinguishes the events and scores that were actually assessed. The coding and repeat checks were AI-assisted. [Agreement results](data/agreement_summary.csv) quantify reproducibility across passes. Independent human agreement remains unmeasured.

| Label | All records | Methods | Recent peer-reviewed examples |
|---|---:|---:|---|
| Existence / abstention head | 33 | 27 | [Do Audio-Visual Segmentation Models Truly Segment Sounding Objects?](https://doi.org/10.1609/aaai.v40i8.37542) · [Generalized Medical Phrase Grounding](https://doi.org/10.1109/tmi.2026.3707568) |
| Confidence / uncertainty | 21 | 12 | [Adaptive Evidential Learning for Temporal-Semantic Robustness in Moment Retrieval](https://doi.org/10.1609/aaai.v40i7.37414) · [When Seeing Is Not Enough: Benchmarking Interactive Visual Grounding in LVLMs](https://doi.org/10.18653/2026.emnlp-main.488) |
| Cycle / REG consistency | 3 | 3 | [Matcher: Segment Anything with One Shot Using All-Purpose Feature Matching](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4df9a5e6bad9e64ebcea453e031142bb-Abstract-Conference.html) · [Robust Referring Video Object Segmentation with Cyclic Structural Consensus](https://openaccess.thecvf.com/content/ICCV2023/html/Li_Robust_Referring_Video_Object_Segmentation_with_Cyclic_Structural_Consensus_ICCV_2023_paper.html) |
| Temporal / cross-view consistency | 5 | 4 | [SAM 3: Segment Anything with Concepts](https://proceedings.iclr.cc/paper_files/paper/2026/hash/e0982cbc81401df3430ee1ff780dc7a2-Abstract-Conference.html) · [On the Consistency of Video Large Language Models in Temporal Comprehension](https://openaccess.thecvf.com/content/CVPR2025/html/Jung_On_the_Consistency_of_Video_Large_Language_Models_in_Temporal_CVPR_2025_paper.html) |
| Self-verification / re-grounding | 11 | 9 | [DeepEyes: Incentivizing "Thinking with Images" via Reinforcement Learning](https://proceedings.iclr.cc/paper_files/paper/2026/hash/cdb347d7516d52a9280ea9d6708911f6-Abstract-Conference.html) · [On Robustness and Chain-of-Thought Consistency of RL-Finetuned VLMs](https://proceedings.mlr.press/v306/zhao26am.html) |
| External verifier | 4 | 3 | [VIRO: Robust and Efficient Neuro-Symbolic Reasoning with Verification for Referring Expression Comprehension](https://openaccess.thecvf.com/content/CVPR2026/html/Park_VIRO_Robust_and_Efficient_Neuro-Symbolic_Reasoning_with_Verification_for_Referring_CVPR_2026_paper.html) |
| Traceable evidence | 28 | 17 | [DeepEyes: Incentivizing "Thinking with Images" via Reinforcement Learning](https://proceedings.iclr.cc/paper_files/paper/2026/hash/cdb347d7516d52a9280ea9d6708911f6-Abstract-Conference.html) · [Grounded Chain-of-Thought for Multimodal Large Language Models](https://openaccess.thecvf.com/content/CVPR2026/html/Wu_Grounded_Chain-of-Thought_for_Multimodal_Large_Language_Models_CVPR_2026_paper.html) |
| Interactive clarification | 7 | 6 | [Learning to Refuse: Refusal-Aware Reinforcement Fine-Tuning for Hard-Irrelevant Queries in Video Temporal Grounding](https://openaccess.thecvf.com/content/CVPR2026/html/Lee_Learning_to_Refuse_Refusal-Aware_Reinforcement_Fine-Tuning_for_Hard-Irrelevant_Queries_in_CVPR_2026_paper.html) · [When Seeing Is Not Enough: Benchmarking Interactive Visual Grounding in LVLMs](https://doi.org/10.18653/2026.emnlp-main.488) |
| None recorded | 286 | 213 | [Affostruction: 3D Affordance Grounding with Generative Reconstruction](https://openaccess.thecvf.com/content/CVPR2026/html/Park_Affostruction_3D_Affordance_Grounding_with_Generative_Reconstruction_CVPR_2026_paper.html) · [Distinguishing semantically similar queries in temporal video grounding via LLM-generated query](https://doi.org/10.1007/s00530-025-02147-z) |

<details><summary><b>Existence / abstention head</b> (33)</summary>

| Paper | Venue | Role |
|---|---|---|
| [Do Audio-Visual Segmentation Models Truly Segment Sounding Objects?](https://doi.org/10.1609/aaai.v40i8.37542) | AAAI 2026 | Method |
| [Generalized Medical Phrase Grounding](https://doi.org/10.1109/tmi.2026.3707568) | IEEE TMI 2026 | Method |
| [GREx: Generalized Referring Expression Segmentation, Comprehension, and Generation](https://doi.org/10.1007/s11263-026-02729-y) | IJCV 2026 (vol. 134, issue 2) | Method |
| [Learning to Refuse: Refusal-Aware Reinforcement Fine-Tuning for Hard-Irrelevant Queries in Video Temporal Grounding](https://openaccess.thecvf.com/content/CVPR2026/html/Lee_Learning_to_Refuse_Refusal-Aware_Reinforcement_Fine-Tuning_for_Hard-Irrelevant_Queries_in_CVPR_2026_paper.html) | CVPR 2026 | Method |
| [Multi-Agent Target-Existence Verification and Learned Mask Geometry Refinement: Winning Report of the MeViS-Text Track at the 8th LSVOS Challenge 2026](https://arxiv.org/abs/2608.11458) | arXiv ⚠️ | Method |
| [PROVE: Probabilistic Visual Grounding via Patch-Level Evidence for Vision-Language Models](https://arxiv.org/abs/2610.32440) | arXiv ⚠️ | Method |
| [Rex-Thinker: Grounded Object Referring via Chain-of-Thought Reasoning](https://iclr.cc/virtual/2026/poster/10008562) | ICLR 2026 | Method |
| [SafeGround: Know When to Trust GUI Grounding Models via Uncertainty Calibration](https://arxiv.org/abs/2602.02419) | ICLR 2026 Workshop (Agentic AI in the Wild); ICML 2026 Workshop (Trustworthy AI for Good) (W) | Method |
| [SAM 3: Segment Anything with Concepts](https://proceedings.iclr.cc/paper_files/paper/2026/hash/e0982cbc81401df3430ee1ff780dc7a2-Abstract-Conference.html) | ICLR 2026 | Method |
| [Teaching MLLMs to Say No: Generalized Referring Expression Comprehension via Refusal Calibrated GRPO](https://arxiv.org/abs/2608.04698) | arXiv ⚠️ | Method |
| [VIRO: Robust and Efficient Neuro-Symbolic Reasoning with Verification for Referring Expression Comprehension](https://openaccess.thecvf.com/content/CVPR2026/html/Park_VIRO_Robust_and_Efficient_Neuro-Symbolic_Reasoning_with_Verification_for_Referring_CVPR_2026_paper.html) | CVPR 2026 | Method |
| [Counterfactual Segmentation Reasoning: Diagnosing and Mitigating Pixel-Grounding Hallucination](https://arxiv.org/abs/2506.21546) | arXiv ⚠️ | Dataset or benchmark |
| [DeRIS: Decoupling Perception and Cognition for Enhanced Referring Image Segmentation through Loopback Synergy](https://doi.org/10.1109/ICCV51701.2025.01854) | ICCV 2025 | Method |
| [Detect Anything via Next Point Prediction](https://arxiv.org/abs/2510.12798) | arXiv ⚠️ | Method |
| [Hierarchical Alignment-enhanced Adaptive Grounding Network for Generalized Referring Expression Comprehension](https://doi.org/10.1609/aaai.v39i8.32867) | AAAI 2025 | Method |
| [MeViS: A Multi-Modal Dataset for Referring Motion Expression Video Segmentation](https://doi.org/10.1109/tpami.2025.3600507) | IEEE TPAMI 2025 | Method |
| [Moment of Untruth: Dealing with Negative Queries in Video Moment Retrieval](https://doi.org/10.1109/wacv61041.2025.00521) | WACV 2025 | Method |
| [Reasoning to Attend: Try to Understand How &lt;SEG&gt; Token Works](https://openaccess.thecvf.com/content/CVPR2025/html/Qian_Reasoning_to_Attend_Try_to_Understand_How_SEG_Token_Works_CVPR_2025_paper.html) | CVPR 2025 | Method |
| [SAM 2: Segment Anything in Images and Videos](https://proceedings.iclr.cc/paper_files/paper/2025/hash/45c1f6a8cbf2da59ebf2c802b4f742cd-Abstract-Conference.html) | ICLR 2025 | Supporting work |
| [Zero-Shot Referring Expression Comprehension via Vison-Language True/False Verification](https://arxiv.org/abs/2509.09958) | arXiv ⚠️ | Method |
| [3D-GRES: Generalized 3D Referring Expression Segmentation](https://doi.org/10.1145/3664647.3680841) | ACM MM 2024 | Method |
| [Described Spatial-Temporal Video Detection](https://arxiv.org/abs/2407.05610) | arXiv ⚠️ | Dataset or benchmark |
| [Ferret: Refer and Ground Anything Anywhere at Any Granularity](https://proceedings.iclr.cc/paper_files/paper/2024/hash/fd6613131889a4b656206c50a8bd7790-Abstract-Conference.html) | ICLR 2024 | Method |
| [GSVA: Generalized Segmentation via Multimodal Large Language Models](https://doi.org/10.1109/CVPR52733.2024.00370) | CVPR 2024 | Method |
| [See Say and Segment: Teaching LMMs to Overcome False Premises](https://openaccess.thecvf.com/content/CVPR2024/html/Wu_See_Say_and_Segment_Teaching_LMMs_to_Overcome_False_Premises_CVPR_2024_paper.html) | CVPR 2024 | Method |
| [Described Object Detection: Liberating Object Detection with Flexible Expressions](https://proceedings.neurips.cc/paper_files/paper/2023/hash/f9fd24fd32eccc14cd3ecd3716a1cbf8-Abstract-Conference.html) | NeurIPS 2023 | Dataset or benchmark |
| [GRES: Generalized Referring Expression Segmentation](https://doi.org/10.1109/CVPR52729.2023.02259) | CVPR 2023 | Method |
| [Multi3DRefer: Grounding Text Description to Multiple 3D Objects](https://doi.org/10.1109/ICCV51070.2023.01397) | ICCV 2023 | Method |
| [RefEgo: Referring Expression Comprehension Dataset from First-Person Perception of Ego4D](https://doi.org/10.1109/iccv51070.2023.01396) | ICCV 2023 | Dataset or benchmark |
| [Robust Referring Video Object Segmentation with Cyclic Structural Consensus](https://openaccess.thecvf.com/content/ICCV2023/html/Li_Robust_Referring_Video_Object_Segmentation_with_Cyclic_Structural_Consensus_ICCV_2023_paper.html) | ICCV 2023 | Method |
| [A Closer Look at Weakly-Supervised Audio-Visual Source Localization](https://doi.org/10.52202/068431-2720) | NeurIPS 2022 | Method |
| [Reliable Visual Question Answering: Abstain Rather Than Answer Incorrectly](https://doi.org/10.1007/978-3-031-20059-5_9) | ECCV 2022 | Analysis or audit |
| [Objects that Sound](https://doi.org/10.1007/978-3-030-01246-5_27) | ECCV 2018 | Method |

</details>

<details><summary><b>Confidence / uncertainty</b> (21)</summary>

| Paper | Venue | Role |
|---|---|---|
| [Adaptive Evidential Learning for Temporal-Semantic Robustness in Moment Retrieval](https://doi.org/10.1609/aaai.v40i7.37414) | AAAI 2026 | Method |
| [Agreement versus Softmax under Spatial Disambiguation](https://arxiv.org/abs/2610.14210) | arXiv ⚠️ | Analysis or audit |
| [Confidence Scores in Open-Vocabulary Detection Are a Biased Mixture of Scale and Semantics](https://arxiv.org/abs/2607.10993) | arXiv ⚠️ | Analysis or audit |
| [Conformal Coverage Guarantees for Any Video Temporal Grounder](https://arxiv.org/abs/2608.07434) | arXiv ⚠️ | Method |
| [PROVE: Probabilistic Visual Grounding via Patch-Level Evidence for Vision-Language Models](https://arxiv.org/abs/2610.32440) | arXiv ⚠️ | Method |
| [SafeGround: Know When to Trust GUI Grounding Models via Uncertainty Calibration](https://arxiv.org/abs/2602.02419) | ICLR 2026 Workshop (Agentic AI in the Wild); ICML 2026 Workshop (Trustworthy AI for Good) (W) | Method |
| [Surrogate Uncertainty for Black-box Visual Grounding](https://arxiv.org/abs/2610.39798) | arXiv ⚠️ | Method |
| [When Seeing Is Not Enough: Benchmarking Interactive Visual Grounding in LVLMs](https://doi.org/10.18653/2026.emnlp-main.488) | EMNLP 2026 | Dataset or benchmark |
| [Zoom Consistency: A Free Confidence Signal in Multi-Step Visual Grounding Pipelines](https://arxiv.org/abs/2604.15376) | arXiv ⚠️ | Method |
| [AVTrustBench: Assessing and Enhancing Reliability and Robustness in Audio-Visual LLMs](https://doi.org/10.1109/ICCV51701.2025.00156) | ICCV 2025 | Dataset or benchmark |
| [Calibrating Uncertainty Quantification of Multi-Modal LLMs using Grounding](https://arxiv.org/abs/2505.03788) | arXiv ⚠️ | Supporting work |
| [Enhancing Trustworthy GUI Grounding via Self-Critiqued Reinforcement Learning](https://arxiv.org/abs/2510.27266) | arXiv ⚠️ | Method |
| [Robust Audio-Visual Segmentation via Audio-Guided Visual Convergent Alignment](https://openaccess.thecvf.com/content/CVPR2025/html/Liu_Robust_Audio-Visual_Segmentation_via_Audio-Guided_Visual_Convergent_Alignment_CVPR_2025_paper.html) | CVPR 2025 | Method |
| [Uncertainty-Aware Medical Diagnostic Phrase Identification and Grounding](https://doi.org/10.1109/tpami.2025.3596878) | IEEE TPAMI 2025 | Method |
| [Beyond Uncertainty: Evidential Deep Learning for Robust Video Temporal Grounding](https://arxiv.org/abs/2408.16272) | arXiv ⚠️ | Method |
| [iKUN: Speak to Trackers without Retraining](https://openaccess.thecvf.com/content/CVPR2024/html/Du_iKUN_Speak_to_Trackers_without_Retraining_CVPR_2024_paper.html) | CVPR 2024 | Method |
| [Described Object Detection: Liberating Object Detection with Flexible Expressions](https://proceedings.neurips.cc/paper_files/paper/2023/hash/f9fd24fd32eccc14cd3ecd3716a1cbf8-Abstract-Conference.html) | NeurIPS 2023 | Dataset or benchmark |
| [Segment Anything](https://doi.org/10.1109/ICCV51070.2023.00371) | ICCV 2023 | Supporting work |
| [GRIT: General Robust Image Task Benchmark](https://arxiv.org/abs/2204.13653) | arXiv ⚠️ | Dataset or benchmark |
| [Reliable Visual Question Answering: Abstain Rather Than Answer Incorrectly](https://doi.org/10.1007/978-3-031-20059-5_9) | ECCV 2022 | Analysis or audit |
| [Giving Commands to a Self-Driving Car: How to Deal with Uncertain Situations?](https://doi.org/10.1016/j.engappai.2021.104257) | Engineering Applications of Artificial Intelligence 2021 | Method |

</details>

<details><summary><b>Cycle / REG consistency</b> (3)</summary>

| Paper | Venue | Role |
|---|---|---|
| [Zoom Consistency: A Free Confidence Signal in Multi-Step Visual Grounding Pipelines](https://arxiv.org/abs/2604.15376) | arXiv ⚠️ | Method |
| [Matcher: Segment Anything with One Shot Using All-Purpose Feature Matching](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4df9a5e6bad9e64ebcea453e031142bb-Abstract-Conference.html) | ICLR 2024 | Method |
| [Robust Referring Video Object Segmentation with Cyclic Structural Consensus](https://openaccess.thecvf.com/content/ICCV2023/html/Li_Robust_Referring_Video_Object_Segmentation_with_Cyclic_Structural_Consensus_ICCV_2023_paper.html) | ICCV 2023 | Method |

</details>

<details><summary><b>Temporal / cross-view consistency</b> (5)</summary>

| Paper | Venue | Role |
|---|---|---|
| [SAM 3: Segment Anything with Concepts](https://proceedings.iclr.cc/paper_files/paper/2026/hash/e0982cbc81401df3430ee1ff780dc7a2-Abstract-Conference.html) | ICLR 2026 | Method |
| [On the Consistency of Video Large Language Models in Temporal Comprehension](https://openaccess.thecvf.com/content/CVPR2025/html/Jung_On_the_Consistency_of_Video_Large_Language_Models_in_Temporal_CVPR_2025_paper.html) | CVPR 2025 | Analysis or audit |
| [SAMWISE: Infusing Wisdom in SAM2 for Text-Driven Video Segmentation](https://openaccess.thecvf.com/content/CVPR2025/html/Cuttano_SAMWISE_Infusing_Wisdom_in_SAM2_for_Text-Driven_Video_Segmentation_CVPR_2025_paper.html) | CVPR 2025 | Method |
| [Four Ways to Improve Verbo-visual Fusion for Dense 3D Visual Grounding](https://doi.org/10.1007/978-3-031-73116-7_12) | ECCV 2024 | Method |
| [VLM-Grounder: A VLM Agent for Zero-Shot 3D Visual Grounding](https://proceedings.mlr.press/v270/xu25c.html) | CoRL 2024 (PMLR 270) | Method |

</details>

<details><summary><b>Self-verification / re-grounding</b> (11)</summary>

| Paper | Venue | Role |
|---|---|---|
| [DeepEyes: Incentivizing "Thinking with Images" via Reinforcement Learning](https://proceedings.iclr.cc/paper_files/paper/2026/hash/cdb347d7516d52a9280ea9d6708911f6-Abstract-Conference.html) | ICLR 2026 | Method |
| [Multi-Agent Target-Existence Verification and Learned Mask Geometry Refinement: Winning Report of the MeViS-Text Track at the 8th LSVOS Challenge 2026](https://arxiv.org/abs/2608.11458) | arXiv ⚠️ | Method |
| [On Robustness and Chain-of-Thought Consistency of RL-Finetuned VLMs](https://proceedings.mlr.press/v306/zhao26am.html) | ICML 2026 (PMLR 306) | Analysis or audit |
| [Open-o3-Video: Grounded Video Reasoning with Explicit Spatio-Temporal Evidence](https://proceedings.mlr.press/v306/meng26e.html) | ICML 2026 (PMLR 306) | Method |
| [SAM 3: Segment Anything with Concepts](https://proceedings.iclr.cc/paper_files/paper/2026/hash/e0982cbc81401df3430ee1ff780dc7a2-Abstract-Conference.html) | ICLR 2026 | Method |
| [VIRO: Robust and Efficient Neuro-Symbolic Reasoning with Verification for Referring Expression Comprehension](https://openaccess.thecvf.com/content/CVPR2026/html/Park_VIRO_Robust_and_Efficient_Neuro-Symbolic_Reasoning_with_Verification_for_Referring_CVPR_2026_paper.html) | CVPR 2026 | Method |
| [On the Consistency of Video Large Language Models in Temporal Comprehension](https://openaccess.thecvf.com/content/CVPR2025/html/Jung_On_the_Consistency_of_Video_Large_Language_Models_in_Temporal_CVPR_2025_paper.html) | CVPR 2025 | Analysis or audit |
| [POPEN: Preference-Based Optimization and Ensemble for LVLM-Based Reasoning Segmentation](https://openaccess.thecvf.com/content/CVPR2025/html/Zhu_POPEN_Preference-Based_Optimization_and_Ensemble_for_LVLM-Based_Reasoning_Segmentation_CVPR_2025_paper.html) | CVPR 2025 | Method |
| [SAM4MLLM: Enhance Multi-Modal Large Language Model for Referring Expression Segmentation](https://doi.org/10.1007/978-3-031-73004-7_19) | ECCV 2024 | Method |
| [ScanReason: Empowering 3D Visual Grounding with Reasoning Capabilities](https://doi.org/10.1007/978-3-031-73242-3_9) | ECCV 2024 | Method |
| [VLM-Grounder: A VLM Agent for Zero-Shot 3D Visual Grounding](https://proceedings.mlr.press/v270/xu25c.html) | CoRL 2024 (PMLR 270) | Method |

</details>

<details><summary><b>External verifier</b> (4)</summary>

| Paper | Venue | Role |
|---|---|---|
| [Surrogate Uncertainty for Black-box Visual Grounding](https://arxiv.org/abs/2610.39798) | arXiv ⚠️ | Method |
| [VIRO: Robust and Efficient Neuro-Symbolic Reasoning with Verification for Referring Expression Comprehension](https://openaccess.thecvf.com/content/CVPR2026/html/Park_VIRO_Robust_and_Efficient_Neuro-Symbolic_Reasoning_with_Verification_for_Referring_CVPR_2026_paper.html) | CVPR 2026 | Method |
| [Calibrating Uncertainty Quantification of Multi-Modal LLMs using Grounding](https://arxiv.org/abs/2505.03788) | arXiv ⚠️ | Supporting work |
| [Zero-Shot Referring Expression Comprehension via Vison-Language True/False Verification](https://arxiv.org/abs/2509.09958) | arXiv ⚠️ | Method |

</details>

<details><summary><b>Traceable evidence</b> (28)</summary>

| Paper | Venue | Role |
|---|---|---|
| [ANCHOR: Audio-Visually Grounded Chain-of-Thought Reasoning Benchmark](https://arxiv.org/abs/2610.22964) | arXiv ⚠️ | Dataset or benchmark |
| [DeepEyes: Incentivizing "Thinking with Images" via Reinforcement Learning](https://proceedings.iclr.cc/paper_files/paper/2026/hash/cdb347d7516d52a9280ea9d6708911f6-Abstract-Conference.html) | ICLR 2026 | Method |
| [EvaOmni: An Evidence-Grounded Benchmark for Audio-Visual Reasoning](https://arxiv.org/abs/2610.28444) | arXiv ⚠️ | Dataset or benchmark |
| [Grounded Chain-of-Thought for Multimodal Large Language Models](https://openaccess.thecvf.com/content/CVPR2026/html/Wu_Grounded_Chain-of-Thought_for_Multimodal_Large_Language_Models_CVPR_2026_paper.html) | CVPR 2026 | Dataset or benchmark |
| [Multi-Agent Target-Existence Verification and Learned Mask Geometry Refinement: Winning Report of the MeViS-Text Track at the 8th LSVOS Challenge 2026](https://arxiv.org/abs/2608.11458) | arXiv ⚠️ | Method |
| [Open-o3-Video: Grounded Video Reasoning with Explicit Spatio-Temporal Evidence](https://proceedings.mlr.press/v306/meng26e.html) | ICML 2026 (PMLR 306) | Method |
| [Rex-Thinker: Grounded Object Referring via Chain-of-Thought Reasoning](https://iclr.cc/virtual/2026/poster/10008562) | ICLR 2026 | Method |
| [SceneCOT: Eliciting Grounded Chain-of-Thought Reasoning in 3D Scenes](https://proceedings.iclr.cc/paper_files/paper/2026/hash/05a3d6c357b596f8ea463e1ccfd441d6-Abstract-Conference.html) | ICLR 2026 | Method |
| [SegCompass: Exploring Interpretable Alignment with Sparse Autoencoders for Enhanced Reasoning Segmentation](https://openaccess.thecvf.com/content/CVPR2026/html/Lu_SegCompass_Exploring_Interpretable_Alignment_with_Sparse_Autoencoders_for_Enhanced_Reasoning_CVPR_2026_paper.html) | CVPR 2026 | Method |
| [Traceable Evidence Enhanced Visual Grounded Reasoning: Evaluation and Method](https://proceedings.iclr.cc/paper_files/paper/2026/hash/f09ab24aa37ae2664b3d923cdb0319b5-Abstract-Conference.html) | ICLR 2026 | Method |
| [V-STaR: Benchmarking Video-LLMs on Video Spatio-Temporal Reasoning](https://openaccess.thecvf.com/content/CVPR2026F/html/Cheng_V-STaR_Benchmarking_Video-LLMs_on_Video_Spatio-Temporal_Reasoning_CVPRF_2026_paper.html) | CVPR 2026 Findings | Dataset or benchmark |
| [Video-HolmesV2: Can MLLMs Reason with Spatio-Temporal Audio-Visual Evidence in Long Videos?](https://arxiv.org/abs/2609.17248) | arXiv ⚠️ | Dataset or benchmark |
| [VideoZeroBench: Probing the Limits of Video MLLMs with Spatio-Temporal Evidence Verification](https://arxiv.org/abs/2604.01569) | arXiv ⚠️ | Dataset or benchmark |
| [What You Ask is What You Ground: Bridging Question Intent to Temporal Evidence for Grounded VideoQA](https://arxiv.org/abs/2608.15708) | arXiv ⚠️ | Method |
| [CG-Bench: Clue-grounded Question Answering Benchmark for Long Video Understanding](https://proceedings.iclr.cc/paper_files/paper/2025/hash/70fa5df8e3300dc30bf19bee44a56155-Abstract-Conference.html) | ICLR 2025 | Dataset or benchmark |
| [Crab: A Unified Audio-Visual Scene Understanding Model with Explicit Cooperation](https://doi.org/10.1109/cvpr52734.2025.01752) | CVPR 2025 | Method |
| [Can I Trust Your Answer? Visually Grounded Video Question Answering](https://openaccess.thecvf.com/content/CVPR2024/html/Xiao_Can_I_Trust_Your_Answer_Visually_Grounded_Video_Question_Answering_CVPR_2024_paper.html) | CVPR 2024 | Dataset or benchmark |
| [GROUNDHOG: Grounding Large Language Models to Holistic Segmentation](https://openaccess.thecvf.com/content/CVPR2024/html/Zhang_GROUNDHOG_Grounding_Large_Language_Models_to_Holistic_Segmentation_CVPR_2024_paper.html) | CVPR 2024 | Method |
| [LLM-Grounder: Open-Vocabulary 3D Visual Grounding with Large Language Model as an Agent](https://doi.org/10.1109/ICRA57147.2024.10610443) | ICRA 2024 | Method |
| [MAIRA-2: Grounded Radiology Report Generation](https://arxiv.org/abs/2406.04449) | arXiv ⚠️ | Method |
| [ReXTime: A Benchmark Suite for Reasoning-Across-Time in Videos](https://doi.org/10.52202/079017-0900) | NeurIPS 2024 (Datasets and Benchmarks Track) | Dataset or benchmark |
| [Talk2BEV: Language-enhanced Bird’s-eye View Maps for Autonomous Driving](https://doi.org/10.1109/icra57147.2024.10611485) | ICRA 2024 | Method |
| [V\*: Guided Visual Search as a Core Mechanism in Multimodal LLMs](https://openaccess.thecvf.com/content/CVPR2024/html/Wu_V_Guided_Visual_Search_as_a_Core_Mechanism_in_Multimodal_CVPR_2024_paper.html) | CVPR 2024 | Method |
| [Visual CoT: Advancing Multi-Modal Language Models with a Comprehensive Dataset and Benchmark for Chain-of-Thought Reasoning](https://proceedings.neurips.cc/paper_files/paper/2024/hash/0ff38d72a2e0aa6dbe42de83a17b2223-Abstract-Datasets_and_Benchmarks_Track.html) | NeurIPS 2024 Datasets and Benchmarks | Method |
| [Toward Explainable 3D Grounded Visual Question Answering: A New Benchmark and Strong Baseline](https://doi.org/10.1109/TCSVT.2022.3229081) | IEEE TCSVT 2023 | Dataset or benchmark |
| [ScanQA: 3D Question Answering for Spatial Scene Understanding](https://openaccess.thecvf.com/content/CVPR2022/html/Azuma_ScanQA_3D_Question_Answering_for_Spatial_Scene_Understanding_CVPR_2022_paper.html) | CVPR 2022 | Method |
| [Graph-Structured Referring Expression Reasoning in the Wild](https://doi.org/10.1109/CVPR42600.2020.00997) | CVPR 2020 | Method |
| [CLEVR-Ref+: Diagnosing Visual Reasoning With Referring Expressions](https://doi.org/10.1109/CVPR.2019.00431) | CVPR 2019 | Dataset or benchmark |

</details>

<details><summary><b>Interactive clarification</b> (7)</summary>

| Paper | Venue | Role |
|---|---|---|
| [CLUE: Crossmodal disambiguation via Language-vision Understanding with attEntion](https://arxiv.org/abs/2602.08999) | arXiv ⚠️ | Method |
| [Learning to Refuse: Refusal-Aware Reinforcement Fine-Tuning for Hard-Irrelevant Queries in Video Temporal Grounding](https://openaccess.thecvf.com/content/CVPR2026/html/Lee_Learning_to_Refuse_Refusal-Aware_Reinforcement_Fine-Tuning_for_Hard-Irrelevant_Queries_in_CVPR_2026_paper.html) | CVPR 2026 | Method |
| [Surrogate Uncertainty for Black-box Visual Grounding](https://arxiv.org/abs/2610.39798) | arXiv ⚠️ | Method |
| [When Seeing Is Not Enough: Benchmarking Interactive Visual Grounding in LVLMs](https://doi.org/10.18653/2026.emnlp-main.488) | EMNLP 2026 | Dataset or benchmark |
| [See Say and Segment: Teaching LMMs to Overcome False Premises](https://openaccess.thecvf.com/content/CVPR2024/html/Wu_See_Say_and_Segment_Teaching_LMMs_to_Overcome_False_Premises_CVPR_2024_paper.html) | CVPR 2024 | Method |
| [Segment Everything Everywhere All at Once](https://proceedings.neurips.cc/paper_files/paper/2023/hash/3ef61f7e4afacf9a2c5b71c726172b86-Abstract-Conference.html) | NeurIPS 2023 | Method |
| [Giving Commands to a Self-Driving Car: How to Deal with Uncertain Situations?](https://doi.org/10.1016/j.engappai.2021.104257) | Engineering Applications of Artificial Intelligence 2021 | Method |

</details>

<a id="benchmarks"></a>

## 🧪 Benchmarks

Each link points to the introducing work. Output and condition labels describe that work as a whole. A particular benchmark split may test only some of them. Check the original protocol before attributing a stress test to a benchmark.

| Benchmark | Family | Outputs in paper | Conditions in paper |
|---|---|---|---|
| [ReferItGame](https://doi.org/10.3115/v1/D14-1086) | Image | mask, 2D box | Ambiguity / distractors |
| [RefCOCO, RefCOCO+](https://doi.org/10.1007/978-3-319-46475-6_5) | Image | 2D box, grounded text | Ambiguity / distractors |
| [Flickr30k Entities](https://doi.org/10.1007/s11263-016-0965-7) | Image | 2D box | Multiple targets |
| [CLEVR-Ref+](https://doi.org/10.1109/CVPR.2019.00431) | Image | 2D box, mask | Ambiguity / distractors, Novel categories / compositions |
| [Cops-Ref](https://doi.org/10.1109/CVPR42600.2020.01010) | Image | 2D box | Ambiguity / distractors, Novel categories / compositions |
| [YouRefIt](https://openaccess.thecvf.com/content/ICCV2021/html/Chen_YouRefIt_Embodied_Reference_Understanding_With_Language_and_Gesture_ICCV_2021_paper.html) | Image | 2D box | Ambiguity / distractors, Missing modality |
| [GRIT](https://arxiv.org/abs/2204.13653) ⚠️ | Image | 2D box, mask | Novel categories / compositions, Domain / sensor shift, Degraded / noisy modality |
| [gRefCOCO](https://doi.org/10.1109/CVPR52729.2023.02259) | Image | mask | Absent target / false premise, Multiple targets |
| [Ref-ZOM](https://doi.org/10.1109/ICCV51070.2023.00376) | Image | mask | Absent target / false premise, Multiple targets |
| [D³](https://proceedings.neurips.cc/paper_files/paper/2023/hash/f9fd24fd32eccc14cd3ecd3716a1cbf8-Abstract-Conference.html) | Image | 2D box | Absent target / false premise, Multiple targets, Novel categories / compositions |
| [ReasonSeg](https://doi.org/10.1109/CVPR52733.2024.00915) | Image | mask, grounded text | Nominal only |
| [PerSeg](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4f44e5c82dc7b0ba4472083e5dedb08e-Abstract-Conference.html) | Image | mask | Ambiguity / distractors, Novel categories / compositions |
| [R²-Bench](https://doi.org/10.1007/978-3-031-72673-6_12) | Image | mask | Domain / sensor shift, Degraded / noisy modality |
| [Ref-L4](https://doi.org/10.1109/CVPRW67362.2025.00056) (W) | Image | 2D box | Ambiguity / distractors, Novel categories / compositions |
| [HalluSegBench](https://arxiv.org/abs/2506.21546) ⚠️ | Image | mask | Absent target / false premise, Ambiguity / distractors |
| [GUI-HalluBench](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Exposing_and_Evaluating_Hallucinations_for_GUI_Grounding_CVPR_2026_paper.html) | Image | point/heatmap, 2D box | Absent target / false premise, Ambiguity / distractors |
| [MM-GCoT](https://openaccess.thecvf.com/content/CVPR2026/html/Wu_Grounded_Chain-of-Thought_for_Multimodal_Large_Language_Models_CVPR_2026_paper.html) | Image | 2D box, grounded text | Nominal only |
| [Charades-STA](https://doi.org/10.1109/iccv.2017.563) | Video | temporal interval | Novel categories / compositions |
| [DiDeMo](https://doi.org/10.1109/iccv.2017.618) | Video | temporal interval | Nominal only |
| [QVHighlights](https://proceedings.neurips.cc/paper_files/paper/2021/hash/62e0973455fd26eb03e91d5741a4a3bb-Abstract.html) | Video | temporal interval | Multiple targets |
| [Ego4D NLQ](https://doi.org/10.1109/cvpr52688.2022.01842) | Video | temporal interval | Long-horizon drift |
| [Charades-CD](https://doi.org/10.1145/3565573) | Video | temporal interval | Ambiguity / distractors, Domain / sensor shift |
| [Charades-STA negatives](https://doi.org/10.1109/wacv61041.2025.00521) | Video | temporal interval | Absent target / false premise, Domain / sensor shift |
| [NExT-GQA](https://openaccess.thecvf.com/content/CVPR2024/html/Xiao_Can_I_Trust_Your_Answer_Visually_Grounded_Video_Question_Answering_CVPR_2024_paper.html) | Video | temporal interval, grounded text | Nominal only |
| [ReXTime](https://doi.org/10.52202/079017-0900) | Video | temporal interval, grounded text | Nominal only |
| [CG-Bench](https://proceedings.iclr.cc/paper_files/paper/2025/hash/70fa5df8e3300dc30bf19bee44a56155-Abstract-Conference.html) | Video | temporal interval, grounded text | Nominal only |
| [V-STaR](https://openaccess.thecvf.com/content/CVPR2026F/html/Cheng_V-STaR_Benchmarking_Video-LLMs_on_Video_Spatio-Temporal_Reasoning_CVPRF_2026_paper.html) | Video | temporal interval, 2D box, grounded text | Nominal only |
| [VideoZeroBench](https://arxiv.org/abs/2604.01569) ⚠️ | Video | temporal interval, 2D box, grounded text | Nominal only |
| [Dang et al. (2026)](https://doi.org/10.1007/s00530-025-02147-z) | Video | temporal interval | Absent target / false premise, Ambiguity / distractors, Degraded / noisy modality |
| [VidSTG](https://doi.org/10.1109/cvpr42600.2020.01068) | Video | tube/track | Ambiguity / distractors |
| [HC-STVG](https://doi.org/10.1109/tcsvt.2021.3085907) | Video | tube/track | Ambiguity / distractors |
| [A2D Sentences](https://doi.org/10.1109/cvpr.2018.00624) | Video | mask | Nominal only |
| [Refer-YouTube-VOS](https://doi.org/10.1007/978-3-030-58555-6_13) | Video | mask | Domain / sensor shift, Long-horizon drift |
| [MeViS](https://doi.org/10.1109/iccv51070.2023.00254) | Video | mask | Ambiguity / distractors, Multiple targets |
| [MeViSv2](https://doi.org/10.1109/tpami.2025.3600507) | Video | grounded text, mask, tube/track | Absent target / false premise, Ambiguity / distractors, Multiple targets |
| [ReVOS](https://doi.org/10.1007/978-3-031-72633-0_6) | Video | mask | Absent target / false premise, Multiple targets |
| [R²-VOS negatives](https://openaccess.thecvf.com/content/ICCV2023/html/Li_Robust_Referring_Video_Object_Segmentation_with_Cyclic_Structural_Consensus_ICCV_2023_paper.html) | Video | mask | Absent target / false premise |
| [RefEgo](https://doi.org/10.1109/iccv51070.2023.01396) | Video | 2D box, tube/track | Absent target / false premise, Ambiguity / distractors |
| [Refer-KITTI](https://doi.org/10.1109/cvpr52729.2023.01406) | Video | tube/track, 2D box | Multiple targets |
| [DVD-ST](https://arxiv.org/abs/2407.05610) ⚠️ | Video | tube/track, 2D box | Absent target / false premise, Multiple targets |
| [VGG-SS](https://doi.org/10.1109/cvpr46437.2021.01659) | Audio and audio-visual | point/heatmap | Novel categories / compositions |
| [Ext. Flickr/VGG-SS](https://doi.org/10.52202/068431-2720) | Audio and audio-visual | point/heatmap | Absent target / false premise, Novel categories / compositions, Missing modality |
| [AVSBench-object](https://doi.org/10.1007/978-3-031-19836-6_22) | Audio and audio-visual | mask | Multiple targets |
| [AVSBench-semantic](https://doi.org/10.1007/s11263-024-02261-x) | Audio and audio-visual | mask | Multiple targets |
| [AVSBench-Robust](https://doi.org/10.1609/aaai.v40i8.37542) | Audio and audio-visual | mask | Absent target / false premise, Multiple targets, Missing modality, Degraded / noisy modality |
| [Ref-AVS](https://doi.org/10.1007/978-3-031-72904-1_12) | Audio and audio-visual | mask | Absent target / false premise, Multiple targets, Novel categories / compositions |
| [OmniAVS](https://doi.org/10.1109/iccv51701.2025.02096) | Audio and audio-visual | mask, grounded text | Absent target / false premise, Multiple targets, Novel categories / compositions |
| [AVE](https://doi.org/10.1007/978-3-030-01216-8_16) | Audio and audio-visual | temporal interval | Missing modality |
| [UnAV-100](https://doi.org/10.1109/cvpr52729.2023.02197) | Audio and audio-visual | temporal interval | Multiple targets, Missing modality |
| [LongVALE](https://doi.org/10.1109/cvpr52734.2025.01766) | Audio and audio-visual | temporal interval, grounded text | Missing modality, Long-horizon drift |
| [AVATAR](https://openaccess.thecvf.com/content/ICCV2025/html/Choi_Whats_Making_That_Sound_Right_Now_Video-centric_Audio-Visual_Localization_ICCV_2025_paper.html) | Audio and audio-visual | point/heatmap | Absent target / false premise, Ambiguity / distractors, Multiple targets |
| [EvaOmni](https://arxiv.org/abs/2610.28444) ⚠️ | Audio and audio-visual | temporal interval, grounded text | Nominal only |
| [Video-HolmesV2](https://arxiv.org/abs/2609.17248) ⚠️ | Audio and audio-visual | temporal interval, 2D box, grounded text | Nominal only |
| [ANCHOR](https://arxiv.org/abs/2610.22964) ⚠️ | Audio and audio-visual | temporal interval, 2D box, grounded text | Missing modality |
| [AVTrace](https://arxiv.org/abs/2609.19991) ⚠️ | Audio and audio-visual | temporal interval, grounded text | Missing modality, Degraded / noisy modality |
| [AVID](https://arxiv.org/abs/2604.13593) ⚠️ | Audio and audio-visual | temporal interval, grounded text | Conflicting modalities |
| [AudioGrounding](https://doi.org/10.1109/icassp39728.2021.9414834) | Audio and audio-visual | temporal interval | Nominal only |
| [Clotho-Moment](https://doi.org/10.1109/icassp49660.2025.10890873) | Audio and audio-visual | temporal interval | Domain / sensor shift |
| [ScanRefer](https://doi.org/10.1007/978-3-030-58565-5_13) | 3D, other sensors and domains | 3D box | Ambiguity / distractors |
| [Nr3D, Sr3D](https://doi.org/10.1007/978-3-030-58452-8_25) | 3D, other sensors and domains | 3D mask | Ambiguity / distractors |
| [SUNRefer](https://doi.org/10.1109/CVPR46437.2021.00597) | 3D, other sensors and domains | 3D box, point/heatmap | Degraded / noisy modality |
| [SUN-Spot](https://doi.org/10.1109/iccvw.2019.00236) (W) | 3D, other sensors and domains | 2D box | Ambiguity / distractors, Domain / sensor shift |
| [Multi3DRefer](https://doi.org/10.1109/ICCV51070.2023.01397) | 3D, other sensors and domains | 3D box | Absent target / false premise, Ambiguity / distractors, Multiple targets |
| [Multi3DRes](https://doi.org/10.1145/3664647.3680841) | 3D, other sensors and domains | 3D mask | Absent target / false premise, Ambiguity / distractors, Multiple targets |
| [EmbodiedScan](https://doi.org/10.1109/CVPR52733.2024.01868) | 3D, other sensors and domains | 3D box | Ambiguity / distractors |
| [ScanReason](https://doi.org/10.1007/978-3-031-73242-3_9) | 3D, other sensors and domains | 3D box, grounded text | Nominal only |
| [Beacon3D](https://openaccess.thecvf.com/content/CVPR2025/html/Huang_Unveiling_the_Mist_over_3D_Vision-Language_Understanding_Object-centric_Evaluation_with_CVPR_2025_paper.html) | 3D, other sensors and domains | 3D box, grounded text | Ambiguity / distractors |
| [ViGiL3D](https://doi.org/10.18653/v1/2025.acl-long.1470) | 3D, other sensors and domains | 3D box | Ambiguity / distractors, Novel categories / compositions |
| [FE-3DGQA](https://doi.org/10.1109/TCSVT.2022.3229081) | 3D, other sensors and domains | 3D box, grounded text | Nominal only |
| [3D-GRAND](https://doi.org/10.1109/CVPR52734.2025.02747) | 3D, other sensors and domains | 3D box, grounded text | Absent target / false premise, Domain / sensor shift |
| [Ref-LERF](https://proceedings.mlr.press/v267/he25h.html) | 3D, other sensors and domains | mask, 3D mask | Ambiguity / distractors |
| [CityRefer](https://doi.org/10.52202/075280-3397) | 3D, other sensors and domains | 3D mask | Nominal only |
| [Mono3DRefer](https://doi.org/10.1609/aaai.v38i7.28525) | 3D, other sensors and domains | 3D box | Ambiguity / distractors |
| [Talk2Car](https://doi.org/10.18653/v1/d19-1215) | 3D, other sensors and domains | 2D box | Ambiguity / distractors |
| [NuPrompt](https://doi.org/10.1609/aaai.v39i8.32902) | 3D, other sensors and domains | tube/track, 3D box | Multiple targets |
| [Talk2BEV-Bench](https://doi.org/10.1109/icra57147.2024.10611485) | 3D, other sensors and domains | grounded text | Nominal only |
| [STRefer](https://doi.org/10.1007/978-3-031-72952-2_26) | 3D, other sensors and domains | 3D box | Nominal only |
| [Talk2Radar](https://doi.org/10.1109/icra55743.2025.11128399) | 3D, other sensors and domains | 3D box | Multiple targets |
| [RGBT-GroundBench](https://doi.org/10.1007/978-3-032-37422-6_24) | 3D, other sensors and domains | 2D box | Missing modality, Degraded / noisy modality |
| [RSVG](https://doi.org/10.1145/3503161.3548316) | 3D, other sensors and domains | 2D box | Nominal only |
| [DIOR-RSVG](https://doi.org/10.1109/tgrs.2023.3250471) | 3D, other sensors and domains | 2D box | Nominal only |
| [RefSegRS](https://doi.org/10.1109/tgrs.2024.3369720) | 3D, other sensors and domains | mask | Nominal only |
| [RRSIS-D](https://doi.org/10.1109/cvpr52733.2024.02517) | 3D, other sensors and domains | mask | Nominal only |
| [MS-CXR](https://doi.org/10.1007/978-3-031-20059-5_1) | 3D, other sensors and domains | point/heatmap | Nominal only |
| [GMPG-ImaGenome](https://doi.org/10.1109/tmi.2026.3707568) | 3D, other sensors and domains | 2D box | Absent target / false premise, Multiple targets, Domain / sensor shift |

<a id="surveys"></a>

## 📖 Surveys

| Survey | Venue | Year |
|---|---|---:|
| [Multimodal Referring Segmentation: A Survey](https://doi.org/10.1007/s11263-026-02943-8) | International Journal of Computer Vision | 2026 |
| [Toward Visual Grounding: A Survey](https://doi.org/10.1109/tpami.2025.3630635) | IEEE Transactions on Pattern Analysis and Machine Intelligence | 2026 |
| [Reasoning Segmentation for Images and Videos: A Survey](https://doi.org/10.1007/s11263-026-02903-2) | International Journal of Computer Vision | 2026 |
| [From Words to Pixels: A Comprehensive Survey on Large Language Models in Visual Segmentation](https://doi.org/10.18653/v1/2026.acl-long.2155) | Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers) | 2026 |
| [Visual Grounding in 2D and 3D: A unified perspective and survey](https://doi.org/10.1016/j.inffus.2025.103625) | Information Fusion | 2026 |
| [A Survey on Video Temporal Grounding With Multimodal Large Language Model](https://doi.org/10.1109/tpami.2025.3615586) | IEEE Transactions on Pattern Analysis and Machine Intelligence | 2026 |
| [Audio-Visual Intelligence in Large Foundation Models](https://arxiv.org/abs/2605.04045) | arXiv | 2026 |
| [Omni Survey for Multimodality Analysis in Visual Object Tracking](https://arxiv.org/abs/2508.13000) | arXiv | 2026 |
| [Multimodal Alignment and Fusion: A Survey](https://doi.org/10.1007/s11263-025-02667-1) | International Journal of Computer Vision | 2026 |
| [Multimodal fusion on low-quality data: A comprehensive survey](https://doi.org/10.1016/j.inffus.2026.104437) | Information Fusion | 2026 |
| [Deep Multimodal Learning with Missing Modality: A Survey](https://openreview.net/forum?id=tc7RFcx4hT) | Transactions on Machine Learning Research | 2026 |
| [Uncertainty-Aware Decision Making in Multimodal Large Language Models](https://arxiv.org/abs/2608.17084) | arXiv | 2026 |
| [Distorted or Fabricated? A Survey on Hallucination in Video LLMs](https://doi.org/10.18653/v1/2026.findings-acl.1325) | Findings of the Association for Computational Linguistics: ACL 2026 | 2026 |
| [Revealing the Seen, Imagining the Beyond: A Survey of Image-Grounded Chain-of-Thought Reasoning in Multimodal LLMs](https://doi.org/10.18653/v1/2026.acl-long.2087) | Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers) | 2026 |
| [Towards Understanding Visual Grounding in Visual Language Models](https://arxiv.org/abs/2509.10345) | arXiv | 2025 |
| [A Survey on Text-Guided 3-D Visual Grounding: Elements, Recent Advances, and Future Directions](https://doi.org/10.1109/tnnls.2025.3584895) | IEEE Transactions on Neural Networks and Learning Systems | 2025 |
| [When LLMs step into the 3D World: A Survey and Meta-Analysis of 3D Tasks via Multi-modal Large Language Models](https://arxiv.org/abs/2405.10255) | arXiv | 2025 |
| [From Waveforms to Pixels: A Survey on Audio-Visual Segmentation](https://arxiv.org/abs/2508.03724) | arXiv | 2025 |
| [A Review of Visual Grounding on Remote Sensing Images](https://doi.org/10.3390/electronics14142815) | Electronics | 2025 |
| [Hallucination of Multimodal Large Language Models: A Survey](https://arxiv.org/abs/2404.18930) | arXiv | 2025 |
| [A Survey on Mechanistic Interpretability for Multi-Modal Foundation Models](https://arxiv.org/abs/2502.17516) | arXiv | 2025 |
| [Reliable and Responsible Foundation Models](https://openreview.net/forum?id=nLJZh4M6S5) | Transactions on Machine Learning Research | 2025 |
| [Multimodal Chain-of-Thought Reasoning: A Comprehensive Survey](https://arxiv.org/abs/2503.12605) | arXiv | 2025 |
| [Thinking with Images for Multimodal Reasoning: Foundations, Methods, and Future Frontiers](https://arxiv.org/abs/2506.23918) | arXiv | 2025 |
| [A survey of methods for addressing the challenges of referring image segmentation](https://doi.org/10.1016/j.neucom.2024.127599) | Neurocomputing | 2024 |
| [Foundations &amp; Trends in Multimodal Machine Learning: Principles, Challenges, and Open Questions](https://doi.org/10.1145/3656580) | ACM Computing Surveys | 2024 |
| [A survey on multimodal large language models](https://doi.org/10.1093/nsr/nwae403) | National Science Review | 2024 |
| [Multimodal Foundation Models: From Specialists to General-Purpose Assistants](https://doi.org/10.1561/0600000110) | Foundations and Trends® in Computer Graphics and Vision | 2024 |
| [Vision-Language Models for Vision Tasks: A Survey](https://doi.org/10.1109/tpami.2024.3369699) | IEEE Transactions on Pattern Analysis and Machine Intelligence | 2024 |
| [Towards Open Vocabulary Learning: A Survey](https://doi.org/10.1109/tpami.2024.3361862) | IEEE Transactions on Pattern Analysis and Machine Intelligence | 2024 |
| [A Survey on Open-Vocabulary Detection and Segmentation: Past, Present, and Future](https://doi.org/10.1109/tpami.2024.3413013) | IEEE Transactions on Pattern Analysis and Machine Intelligence | 2024 |
| [Adventures of Trustworthy Vision-Language Models: A Survey](https://doi.org/10.1609/aaai.v38i20.30275) | Proceedings of the AAAI Conference on Artificial Intelligence | 2024 |
| [A Survey on Hallucination in Large Vision-Language Models](https://arxiv.org/abs/2402.00253) | arXiv | 2024 |
| [Explainable and Interpretable Multimodal Large Language Models: A Comprehensive Survey](https://arxiv.org/abs/2412.02104) | arXiv | 2024 |
| [Temporal Sentence Grounding in Videos: A Survey and Future Directions](https://doi.org/10.1109/tpami.2023.3258628) | IEEE Transactions on Pattern Analysis and Machine Intelligence | 2023 |
| [A Survey on Temporal Sentence Grounding in Videos](https://doi.org/10.1145/3532626) | ACM Transactions on Multimedia Computing, Communications, and Applications | 2023 |
| [A Survey on Video Moment Localization](https://doi.org/10.1145/3556537) | ACM Computing Surveys | 2023 |
| [Learning in Audio-visual Context: A Review, Analysis, and New Perspective](https://arxiv.org/abs/2208.09579) | arXiv | 2022 |
| [Referring Expression Comprehension: A Survey of Methods and Datasets](https://doi.org/10.1109/tmm.2020.3042066) | IEEE Transactions on Multimedia | 2021 |
| [Deep Audio-visual Learning: A Survey](https://doi.org/10.1007/s11633-021-1293-0) | International Journal of Automation and Computing | 2021 |
| [Multimodal Machine Learning: A Survey and Taxonomy](https://doi.org/10.1109/tpami.2018.2798607) | IEEE Transactions on Pattern Analysis and Machine Intelligence | 2019 |

<a id="data-and-scripts"></a>

## 📦 Data and scripts

| Resource | Contents |
|---|---|
| [Records in CSV](data/literature_db.csv) · [JSONL](data/literature_db.jsonl) · [BibTeX](data/references.bib) | Facets, models, datasets, metrics, limitations, source links and references |
| [Codebook](data/codebook.md) · [Corrections](data/corrections/) · [Counts](data/facet_counts.csv) | Current definitions, decisions and label totals |
| [Benchmark values](data/benchmark_values.csv) · [Decision rates](data/explicit_decision_rates.csv) | Source tables and settings, including a narrow subset of 25 explicit decision rates from 12 works |
| [Search records](search/) · [Historical gap searches](data/gap_search/) | Queries, candidate records and scope decisions |
| [Original coding exercise](data/icr/) · [Full-text audit](data/fulltext_audit/) · [Agreement](data/agreement_by_label.csv) | AI-assisted checks by label and source |
| [Method sensitivity](data/method_sensitivity.csv) · [Scope](data/H_by_scope.csv) | Effects of the revised eligibility and mechanism rules |
| [Bibliometrics](data/bibliometrics/) · [Timeline](data/timeline.csv) | Historical search counts and selected milestones |
| [Diagnostic](diagnostic/) | Separate diagnostic exercise and reproduction files |
| [Data rebuild](data/rebuild.py) · [Scripts](scripts/) · [Index catalog](scripts/readme_catalog.json) | Rebuild the coding tables and regenerate this index |

Compare results only when the benchmark version, split, metric, supervision, training data and evaluation protocol match.

To reproduce the index from the repository root, run these commands with Python 3.9 or later. These commands use the standard library and work offline. For the [complete offline checks](scripts/README.md), including the paired evaluation, install NumPy and run `python3 -B scripts/verify_release.py`.

```sh
python3 -B data/rebuild.py
python3 -B scripts/build_readme.py
python3 -B scripts/build_readme.py --check
```

## 🤝 Contributing

Open an issue or pull request with the title, venue, official source and any relevant table or section. For corrections, include the affected record and the evidence for the change.

<a id="citation"></a>

## 📝 Citation

The survey is a manuscript in preparation. Use the following provisional citation until publication.

```bibtex
@misc{orvatinia2026reliable,
  title  = {Reliable Multimodal Grounding: A Survey},
  author = {Orvati Nia, Fahimeh},
  year   = {2026},
  note   = {In preparation},
  url    = {https://github.com/fahimehorvatinia/awesome-reliable-grounding}
}
```

Please cite [Awesome Reliable Multimodal Grounding](https://github.com/fahimehorvatinia/awesome-reliable-grounding) with the commit identifier and access date for the version you used. Cite the original papers when using their methods, datasets or results.

## 📄 License

List and data under [CC BY 4.0](LICENSE) · Scripts under [MIT](scripts/LICENSE)
