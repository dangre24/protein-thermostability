# Exploratory Data Analysis

## Objective

Investigate the distributions of protein melting temperatures and sequence lengths and determine whether protein length is associated with thermostability.

## Methodology

Exploratory data analysis was performed exclusively on the cleaned training partition containing 22,322 observations. Validation and test observations were excluded from this analysis.

Python libraries used:
- Pandas
- Matplotlib
- Seaborn

## Descriptive Statistics

| Statistic | Melting Temperature (°C) | Sequence Length (AA) |
|---|---:|---:|
| Count | 22,322 | 22,322 |
| Mean | 51.66 | 546.44 |
| Standard deviation | 10.71 | 558.61 |
| Minimum | 27.58 | 27 |
| 25th percentile | 45.48 | 255 |
| Median | 49.39 | 415 |
| 75th percentile | 54.20 | 660 |
| Maximum | 98.90 | 35,213 |

## Correlation Analysis

| Metric | Result |
|---|---:|
| Pearson correlation | -0.135797 |
| Spearman correlation | -0.181088 |
| R² (simple linear regression with intercept) | 0.018441 |
| Variance explained | 1.8441% |

## Scientific Findings

- Melting temperatures exhibit a right-skewed distribution.
- Protein sequence lengths exhibit a strongly right-skewed distribution.
- Logarithmic scaling improves visualization of sequence length distributions.
- Protein length exhibits a weak negative relationship with melting temperature.
- Protein length alone explains approximately 1.84% of melting temperature variation under a simple linear regression.
- The results do not support the initial hypothesis that longer proteins generally have higher melting temperatures.

## Generated Figures

1. melting_temp_distribution.png
2. seq_len_distribution.png
3. seq_len_distribution_log.png
4. length_vs_temperature.png
5. correlation_heatmap.png

## Limitations

- Correlation does not establish causation.
- Repeated protein sequences may influence descriptive statistics and correlations.
- Nonlinear relationships may not be captured by Pearson correlation.
- Sequence length alone does not capture the biochemical complexity of proteins.
- Predictive performance on unseen proteins has not yet been evaluated.
- The original linear sequence length histogram was retained from an earlier version of the analysis script.

## Next Steps

Calculate additional biochemical sequence features, including molecular weight, amino acid composition, hydrophobicity, aromaticity, and isoelectric point. Investigate their relationships with protein thermostability and their potential contributions to machine learning models.