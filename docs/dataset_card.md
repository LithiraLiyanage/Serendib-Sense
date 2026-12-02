# Dataset Card — Serendib Sense

## Overview

Serendib Sense uses the English-language Sri Lankan Tourism Review Sentiment-Rating Incongruence Dataset, which includes 16,156 attraction reviews covering 2010–2023 and 11 attraction categories. The upstream corpus has 21 columns. This project's task is three-class prediction of rating-derived sentiment using review text.

- Upstream dataset: [UOM-CSE-E23/Sri-Lankan-Tourism-Review-Incongruence](https://huggingface.co/datasets/UOM-CSE-E23/Sri-Lankan-Tourism-Review-Incongruence)
- Derived dataset DOI: [10.57967/hf/9407](https://doi.org/10.57967/hf/9407)
- Original source DOI: [10.17632/2nbvx5m4hs.1](https://doi.org/10.17632/2nbvx5m4hs.1)
- Language: English.
- License: CC BY 4.0 (original and derived dataset).

## Label construction

| Star ratings | Target class |
|---|---|
| 1–2 | negative |
| 3 | neutral |
| 4–5 | positive |

The target is the upstream `Rating_Class` field, normalized to lowercase. The upstream `Sentiment` variable is model-generated and retained as `model_sentiment` for analysis, not as the supervised target or an input feature. Neither rating nor geographic metadata is passed to the classifiers. The independent manual annotation subset described by the upstream dataset authors is not used as ground truth in this project.

## Preprocessing

Implemented in [preprocess.py](../src/preprocess.py):

1. Validate required columns.
2. Normalize title/body with NFKC, mask URLs and email addresses, and collapse whitespace.
3. Combine cleaned title and body.
4. Exclude empty review bodies and invalid labels.
5. Identify exact case-insensitive text duplicates; remove conflicting-label groups and keep one record per remaining duplicate key.
6. Generate 24-character truncated SHA-256 review IDs from the case-folded cleaned text.
7. Preserve selected metadata; assign the English language tag from dataset scope, not a language detection model.

| Processing stage | Records |
|---|---:|
| Original | 16,156 |
| Invalid removed | 0 |
| Conflicting records removed | 2 |
| Other duplicates removed | 6 |
| Cleaned | 16,148 |

## Distribution

| Class | Count | Share |
|---|---:|---:|
| Positive | 12,840 | 79.51% |
| Neutral | 2,164 | 13.40% |
| Negative | 1,144 | 7.08% |
| Total | 16,148 | 100% (before rounding) |

## Split protocol

A stratified 70/15/15 review-level split is created with seed 42. All model families use the same assignments. The split script checks that review identifiers do not overlap across partitions.

| Split | Records |
|---|---:|
| Train | 11,303 |
| Validation | 2,422 |
| Test | 2,423 |

The transformer export excludes the test split. The final evaluation records a SHA-256 fingerprint of the test identifiers: `8556ca3ff48ae12fc9c3c1f0f33ac0ef4dc55ff7b041613a97f04ded40712548`.

## Processed schema

| Field | Role |
|---|---|
| review_id | Stable identifier for cleaned text |
| review_text | Combined title and body; model input |
| sentiment | Rating-derived class; supervised target |
| model_sentiment | Upstream predicted sentiment; analysis only |
| label_source | Constant rating |
| rating | Original numerical rating; not a model feature |
| location, city, province, district, category | Tourism context; not model features |
| language | English scope tag |
| review_length | Character length of combined text |

## Limitations and responsible use

Rating and text sentiment can disagree. The cleaned dataset is positive-skewed, non-random and geographically uneven. Exact duplicate removal does not remove paraphrases; review-level splitting cannot guarantee independence by destination, reviewer or time. Historical English reviews cannot represent all Sri Lankan tourists or languages. Email and URL masking is not full anonymization; avoid exposing identifiable text or profiling individuals.

## Attribution and reproducibility

Sewwandi, T. (2023). *Tourism and Travel Reviews: Sri Lankan Destinations* (v1). Mendeley Data. https://doi.org/10.17632/2nbvx5m4hs.1

Abaiyan, R., Sutharsan, R., Amantha, K., Krishnathas, A., Rauff, A., Sriyathurshan, K., Narasinghe, P., Munasinghe, N., de Silva, N., & Wickramanayake, S. (2026). *Sri Lankan Tourism Review Sentiment-Rating Incongruence Dataset* (v1.0.0). Hugging Face. https://doi.org/10.57967/hf/9407

The project applied the processing and splitting described above. Data licensing is separate from the MIT code license. The exact downloaded upstream revision was not pinned in the original collection script; record it for subsequent experiments.

Evidence: [preprocessing summary](../reports/preprocessing_summary.json), [training metrics](../reports/training_metrics.json), [final evaluation](../reports/final_research_results.json).
