# Search records and evidence assessments

The original 373-work corpus closed on 17 November 2026. The [query ledger](original_queries.csv) preserves 402 recovered attempts, including repetitions, metadata checks and unsuccessful searches. The [survey bibliography](surveys41.bib) lists 41 sources. The [consolidated historical log](../data/gap_search/reliability_gapsearch.md) preserves all ten topic searches and their original judgements. Some discovery queries, results and screening rejections cannot be reconstructed.

The [revised evidence assessments](evidence_notes.md) revisit selected claims without changing corpus membership. Evidence used in the synthesis covers 2014 through 17 November 2026. The retrieval passes overlap, so their totals cannot be added.

## Supplementary searches

The [query register](queries.csv) records the requests, dates and counts. Each service file groups hits by identifier and preserves query membership and screening flags.

| Search | Rows | Distinct IDs | Screening |
| --- | ---: | ---: | --- |
| [DBLP](DBLP_records.csv), D01–D14 | 7,490 | 6,160 | 151 flagged IDs, 132 normalised titles |
| DBLP, D01–D30 including the core queries | 7,715 | 6,260 | 182 flagged IDs, 157 normalised titles |
| [OpenAlex](OpenAlex_records.csv), G1T1–G4T3 | 53 | 48 | [All 48 assessed](OpenAlex_screen.csv) |
| [OpenAlex restricted to IEEE](IEEE-publisher_records.csv), 16 complete exports | 933 | 761 | 11 flagged IDs |

- On 18 December 2026, core DBLP SPARQL queries matched two case-insensitive title substrings. D15–D30 added condition terms. Retrieval had no date limit. The [filters](filters.py) normalise titles by lowercasing and removing characters outside a–z and 0–9.
- The same day, 12 cross-publisher OpenAlex queries searched titles and abstracts within the publication window. They combined four tasks (3D, video, audio-visual and visual referring) with three groups of tests (missing or conflicting inputs, calibration or selection including conformal prediction, and audits, interventions or attacks).
- The 20 November 2026 OpenAlex exports use IEEE publisher lineage P4310319808 from 2014 with no end date. Split requests replaced two oversized queries. A narrower phrase filter screened titles and available abstracts. Coverage is limited to indexed records.
- Six [domain-restricted web searches](Xplore_domain_web_queries.csv) on 18 December returned one IEEE Xplore publisher result. Direct Xplore page and metadata requests returned HTTP 418 and 403 respectively. The Scopus Search API returned 401 for the 3D missing-modality query. Failed requests provide no evidence of absence.

## Interpretation and reproduction

An AI assistant screened titles and available abstracts, then checked selected papers, result tables or publisher records where accessible. Only relevant prediction and test protocols informed the ratings. The register retains grey literature and near misses. Keyword filters can miss experiments, abstracts may be missing and indexed dates can be wrong. A zero applies only to that query. Screening did not include every full text or independent human validation.

The evidence assessments group versions of a work, favouring confirmed publications. Reports can share authors, data or models, so report counts cannot establish independent replication.

From the repository root, run `python3 -B search/reproduce.py` to check archived totals, memberships and screening coverage offline. It recomputes DBLP flags from titles and uses saved IEEE flags because full abstracts are unavailable here. Optional `--online` requires `requests`, reruns the registered index queries and text filters, and writes results in a dated directory. Index changes can affect results.
