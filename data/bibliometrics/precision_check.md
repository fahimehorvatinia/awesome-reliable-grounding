# Historical precision check for publication counts

The original search used Semantic Scholar bulk results retrieved on 17 November 2026. The [original query script](https://github.com/fahimehorvatinia/awesome-reliable-grounding/blob/2ba9baef0a0e1e3f23e0556ec4ceeab038b63eff/scripts/bibliometrics.py) retained up to the first 60 titles returned for each 2024 query. The audio-visual and 3D queries returned 33 and 50 records respectively. The original protocol describes a uniform random sample of 20 titles per family from those results, with a fixed seed and manual judgements. The numerical seed and complete title-level judgements are unavailable here. Precision is the fraction of sampled titles about a grounding task in the family or a corresponding method, dataset or analysis.

| family | query version | on-topic / 20 | estimated precision | used in the original figure? |
|---|---|---|---|---|
| image | v1 | 19 | 0.95 | yes |
| video (temporal, spatio-temporal, RVOS, RMOT) | v1 | 18 | 0.90 | yes |
| audio-visual | v1 (any "sound source localization") | ~4 | ~0.2 (acoustics papers) | no |
| audio-visual | v2 (+visual terms) | ~10 | ~0.5 | no |
| audio-visual | v3 (strict phrases) | 18 | 0.90 | yes |
| 3D | v1 | 19 | 0.95 | yes |
| MLLM grounding | v2 | 9 | 0.45 | no (general MLLM papers that list grounding as one capability) |
| reliability (keyword) | v2 | 4 | 0.20 | no (see [curated counts](reliability_curated.csv)) |

Off-topic results included grounded text-to-video generation and audio-visual QA for video, binaural audio generation and a general survey for audio-visual v3, and semi-supervised semantic segmentation for 3D. The reliability query also retrieved efficiency, weakly supervised and dataset papers using generic terms such as “robustness” and “uncertainty”.

The [archived counts](trend_counts.csv) cover Computer Science records matching title or abstract terms, including preprints and duplicate versions. The 2026 counts stop on 17 November. Strict phrases can reduce recall. These samples cannot establish annual precision, recall or field-wide growth.
