
# Dataset Documentation

## Dataset Source

- Dataset: FLIP Meltome
- Benchmark: Mixed Split
- Repository: https://github.com/J-SNACKKB/FLIP
- Original study: Jarzab et al. (2020)
- DOI: 10.1038/s41592-020-0801-4
- FLIP modified dataset license: AFL-3.0
- Date acquired: December 25, 2026

## Research Objective

Predict protein melting temperature using biochemical
sequence features and protein language model embeddings.

## Dataset Structure

Total observations: 27,951

| Column | Description |
|---|---|
| sequence | Protein amino acid sequence |
| target | Thermostability regression target |
| set | Training or testing assignment |
| validation | Validation assignment |

## Dataset Partitions

- Training: 22,335 observations
- Validation: 2,482 observations
- Testing: 3,134 observations

The original FLIP benchmark partitions will be preserved
to reduce the risk of data leakage.

## Preliminary Training Statistics

| Statistic | Temperature (Celsius) | Sequence Length |
|---|---:|---:|
| Mean | 51.61 | 547.78 |
| Median | 49.39 | 415 |
| Standard deviation | 10.63 | 570.79 |
| Minimum | 28.25 | 27 |
| Maximum | 98.83 | 35,213 |

## Data Quality

- No missing protein sequences.
- No missing target values.
- No missing training or testing assignments.
- Missing validation flags are expected under the
  documented benchmark design.

## Limitations

- Duplicate sequences have not been investigated.
- Nonstandard amino acids have not been investigated.
- Extremely long sequences require further investigation.
- Exact benchmark target derivation requires verification.
- Dataset partition cross-tabulation requires confirmation.
- No machine learning models have been trained.

## Data Storage

Raw datasets are stored locally in data/raw/ and excluded
from GitHub through .gitignore.

## Next Steps

1. Verify dataset quality.
2. Investigate duplicate sequences.
3. Identify nonstandard amino acids.
4. Develop a reproducible data cleaning pipeline.
5. Conduct exploratory data analysis.
6. Extract biochemical sequence features.
