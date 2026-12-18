# Paired validation checks

This folder contains the 924 query-level outcomes behind Supplementary Section S7. The 77 images meet one deterministic contrast criterion in RefCOCO validation. The two additional gRefCOCO prompts on each image need not refer to the objects in the directional contrast. No prompt or image was selected using model scores. There is no training or threshold tuning. The separate training example in main Figure 5 was excluded.

## Recompute the statistics

Run `python summarise.py` in this directory with NumPy installed. Each JSON line stores the image ID, source annotation locator, prompt, prediction count, confidence scores, boxes, ground truth count, IoU matrix (rows are targets), and strict match indicator. For SAM 3 the IoUs are mask IoUs. The supplied boxes are ancillary, and the per-pixel predictions are not redistributed. The program checks the 924 exact decisions and that the two systems were tested on the same inputs. All paired denominators are images, and brightness results pool the two directional queries per image. The intervals in metrics.csv use Wilson scores for one observation per image, or 10,000 percentile bootstrap resamples of whole images (NumPy default_rng seed 20261218) for outcomes pooled across two queries. The clean-minus-dim entry is a signed difference in percentage points. A correctness flip compares the two correctness indicators for one prompt, not the two predicted boxes. Directional results have no random case selection.

## Re-run the models

Use a scratch copy of this folder with the two JSONL outputs moved aside. Use the licensed original data and model snapshots and point the environment variables below at the local files. The scripts run offline by default. The original environment used Python 3.12, PyTorch 2.5.1+cu118, Transformers 5.3.0, NumPy 2.3.3, Pillow 11.0.0 and pycocotools on a GeForce RTX 4090. Model inputs are processed one at a time, in evaluation mode, without mixed precision. Model revision IDs are fixed in evaluate.py. Floating-point and decoder differences can change scores near the thresholds.

```bash
export REF_FILE=/path/to/refcoco_val.json
export GREF=/path/to/grefcoco
python select_cases.py
python evaluate.py dino
python evaluate.py sam3
python summarise.py
```

Use PaDT-MLLM/RefCOCO revision 63c2c228081b35e6023f903e1adbebbacc09d0a2. GREF should contain grefs(unc).json, instances.json and images/train2014/COCO_train2014_*.jpg. Inputs can be checked with these SHA-256 hashes.

| File | SHA-256 |
|---|---|
| refcoco_val.json | 3a59267d9481e47c1f3045ef87dfb2cac2638f9c384b3aa524a36a49e342bc2e |
| grefs(unc).json | cc37c5ff95373c78a6a3f98b4c7bc67fde387ea8514752a1392db64223eb3366 |
| instances.json | 7f86adb7f4c39db19c7f02a3cc604d17f8016e4c4e8312652d0acc4eae3a2cbd |

The directional test uses one whole-word left/right substitution after lowercasing and trimming. It excludes a left query containing the string "right". The two target boxes must have disjoint horizontal extents in the queried order. Lexicographic order followed by source line number selects one pair per image. The multi-target condition uses two distinct annotation IDs. The lowest reference ID and first sentence within each gRefCOCO condition determine the prompt. These are deliberately narrow, annotation-based checks of behaviour, with no human revalidation or inference about all grounding tasks.

## Recheck the separate Figure 5 illustration

With the same GREF and model environment, run `python verify_fig5.py`. It runs all five inputs for both models and compares the recorded results with fig5_archive.json. The included fig5_rerun.json matched every stored field at its original reporting precision. This script intentionally reproduces the original figure's scoring procedure and mask-derived pixel boxes, which differ from the released boxes used for the 77 validation images. Its candidate-count mismatches are decided by cardinality, and no multi-target prediction here has the same cardinality as the target. The validation scoring code separately enforces a one-to-one match.

## Common-output control

Run `python check_target_separation.py` with REF_FILE and GREF set as above. The script verifies the target areas, strictly positive horizontal gaps and disjoint masks recorded in target_separation.csv. All 77 pairs passed. A fixed prediction with area p cannot reach IoU at least 0.5 with two disjoint targets of different areas a and b. If it did, its two intersections would sum to at least (2p+a+b)/3 but at most the smaller of p and a+b. This forces p=a+b and each target area to equal p/2. The unequal box areas and unequal mask areas exclude this limiting case in both representations.
