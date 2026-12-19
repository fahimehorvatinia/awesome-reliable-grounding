# Paired evaluation

Supplementary Section S7 evaluates 77 RefCOCO validation images with six inputs per image and two models (924 predictions). All eligible images were included. Selection used annotations alone, with no training, threshold tuning or human revalidation. The results describe this selected set. The training image in Figure 5 is separate.

## Recompute the results offline

From the repository root, run `python3 -B diagnostic/summarise.py` with NumPy. It checks that both systems received the same queries, verifies each decision and regenerates [metrics.csv](metrics.csv).

The [Grounding DINO-T](dino.jsonl) and [SAM 3](sam3.jsonl) records give image and annotation IDs, queries, prompts, scores, boxes, target and prediction counts, IoU matrices (one row per target) and correctness. Exact matches require equal counts and a one-to-one assignment at IoU ≥ 0.5. Empty predictions match empty targets. DINO-T uses its highest-scoring box. SAM 3 uses mask IoUs with detection and mask thresholds of 0.5. Its boxes are ancillary and pixel predictions are unavailable here.

The 95% intervals use Wilson scores for one observation per image. Pooled outcomes use both directional queries and 10,000 percentile bootstrap resamples of whole images (NumPy `default_rng`, seed 20261218). Clean minus dim is a signed percentage-point difference. A flip records a change in correctness for the same query.

## Rerun inference with licensed inputs

Work in a scratch copy of this directory and move both prediction files aside. The scripts use local model snapshots by default. [evaluate.py](evaluate.py) pins the model revisions. The original environment used Python 3.12, PyTorch 2.5.1+cu118, Transformers 5.3.0, NumPy 2.3.3, Pillow 11.0.0 and pycocotools on a GeForce RTX 4090. Inference uses evaluation mode, one input at a time, without mixed precision. Decoder and numerical differences can affect borderline scores.

Use PaDT-MLLM/RefCOCO revision `63c2c228081b35e6023f903e1adbebbacc09d0a2`. The gRefCOCO directory must contain both annotation files below and `images/train2014/COCO_train2014_*.jpg`.

```sh
export REF_FILE=/path/to/refcoco_val.json
export GREF=/path/to/grefcoco
python3 -B select_cases.py
python3 -B evaluate.py dino
python3 -B evaluate.py sam3
python3 -B summarise.py
```

| File | SHA-256 |
|---|---|
| refcoco_val.json | 3a59267d9481e47c1f3045ef87dfb2cac2638f9c384b3aa524a36a49e342bc2e |
| grefs(unc).json | cc37c5ff95373c78a6a3f98b4c7bc67fde387ea8514752a1392db64223eb3366 |
| instances.json | 7f86adb7f4c39db19c7f02a3cc604d17f8016e4c4e8312652d0acc4eae3a2cbd |

## Selection and controls

After lowercasing and trimming, each single-object pair differs by one whole-word substitution of “left” with “right”. The left query must exclude the string “right”. Boxes must be horizontally disjoint and in the queried order. Lexicographic order, then source line number, breaks ties. Both prompts run on the original image and at 60% brightness, rounding down per channel.

The original image also receives absent-target and two-instance gRefCOCO prompts. Each uses the first sentence of the lowest eligible reference ID. The two distinct annotation IDs can refer to different objects from the directional pair.

With the same inputs, `python3 -B check_target_separation.py` regenerates [target_separation.csv](target_separation.csv). All 77 pairs have positive horizontal gaps, disjoint masks and unequal areas in both representations. A fixed prediction of area p can reach IoU ≥ 0.5 with two disjoint targets of areas a and b only if its combined intersections are at least (2p+a+b)/3 and at most min(p,a+b). This forces p = a+b and each target area to equal p/2, excluded here.

## Figure 5

Run `python3 -B verify_fig5.py` in the same environment to compare five inputs per model with [the archive](fig5_archive.json). The [saved rerun](fig5_rerun.json) matched all fields at the reported precision. This illustration uses mask-derived pixel boxes. The validation analysis uses released boxes. For the illustration, cardinality alone ruled out every multi-target prediction.
