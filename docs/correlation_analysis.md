# Biochemical Feature Correlation Analysis

## Objective

Investigate relationships between biochemical sequence features and protein melting temperature, while identifying potential redundancy among predictors.

## Methodology

Correlation analysis was performed exclusively on the training partition, consisting of 22,322 observations and 31 biochemical features.

Pearson correlation was used to evaluate linear relationships, while Spearman correlation was used to evaluate monotonic relationships.

Features were ranked by absolute correlation coefficients while retaining their original correlation signs.

A Pearson feature correlation matrix was constructed, and its upper triangle was extracted to identify 465 unique feature pairs. An absolute correlation threshold of 0.80 was selected to screen for highly correlated predictors.

## Results

### Feature Relationships with Melting Temperature

| Feature | Pearson correlation |
|---|---:|
| Serine composition | -0.303259 |
| Glutamine composition | -0.252443 |
| Alanine composition | 0.247356 |
| Leucine composition | 0.245267 |
| Aliphatic index | 0.244805 |
| Arginine composition | 0.234674 |

No individual biochemical feature demonstrated a strong linear or monotonic relationship with melting temperature.

### Feature Redundancy

Six of the 465 unique feature pairs met the selected correlation threshold.

| Feature pair | Pearson correlation |
|---|---:|
| Sequence length and molecular weight | 0.999432 |
| Glutamic acid and acidic residue percentage | 0.863188 |
| Isoelectric point and charge composition difference | 0.841016 |
| Acidic and charged residue percentages | 0.829613 |
| Hydrophobicity and aliphatic index | 0.824937 |
| Basic and charged residue percentages | 0.808653 |

## Scientific Interpretation

Protein thermostability appears to have limited individual associations with the biochemical descriptors investigated. Machine learning models may capture combined effects, nonlinear relationships, and interactions between multiple features.

Highly correlated predictors may introduce redundancy and complicate model interpretation. Several observed relationships arise directly from the mathematical definitions of the biochemical descriptors.

## Limitations

- Correlation does not establish causation.
- Organism-specific effects were not controlled.
- Pairwise correlations cannot identify all multivariate dependencies.
- Amino acid composition percentages are mathematically constrained to sum to 100%.
- Repeated protein measurements may influence observed correlations.
- The 0.80 threshold is a screening convention rather than a universal feature removal criterion.
- Predictive performance has not yet been evaluated.

## Next Steps

Develop baseline regression models, evaluate predictive performance, investigate nonlinear modeling approaches, and assess the contribution of biochemical features to protein thermostability prediction.