# Biochemical Feature Engineering

## Objective

Transform protein amino acid sequences into numerical
biochemical features for machine learning-based
prediction of protein thermostability.

## Input Dataset

- Source: data/processed/meltome_cleaned.csv
- Observations: 27,866
- Original columns: 6
- Target variable: experimental melting temperature (°C)

## Feature Extraction

Biopython's ProteinAnalysis class was used to calculate
24 sequence-derived biochemical features.

| Feature | Units |
|---|---|
| Sequence length | Amino acid residues |
| Molecular weight | Daltons (Da) |
| Hydrophobicity (GRAVY) | Kyte-Doolittle score |
| Aromaticity | Fraction (0–1) |
| Amino acid composition | Percentage (0–100) |

Amino acid composition accounts for 20 individual
features, one for each standard amino acid.

## Methodology

1. Load the cleaned Meltome dataset.
2. Define a reusable feature extraction function.
3. Apply the function to every protein sequence.
4. Convert feature dictionaries into a DataFrame.
5. Validate numerical and biochemical properties.
6. Combine features with the original dataset.
7. Remove the duplicate sequence length column.
8. Export and reload the processed feature dataset.

## Quality Control

- Missing feature values: 0
- All feature values finite: True
- Amino acid composition totals approximately 100%
- Sequence lengths match original dataset: True
- Row indices match: True
- Molecular weights greater than zero: True
- Aromaticity within 0–1: True
- Hydrophobicity within -4.5–4.5: True
- Unique column names: True

## Final Dataset

- File: data/processed/meltome_features.csv
- File size: approximately 26 MB
- Observations: 27,866
- Total columns: 29
- Biochemical features: 24

## Dataset Partitions

| Partition | Observations |
|---|---:|
| Training | 22,322 |
| Validation | 2,417 |
| Testing | 3,127 |

Original partition assignments were preserved.

## Limitations

- Amino acid composition does not capture sequence order.
- Sequence-derived features do not directly represent
  three-dimensional protein structure.
- Some biochemical features contain redundant information.
- The extraction function assumes cleaned, valid sequences.
- Validation checks currently report results rather than
  automatically stopping execution when a check fails.
- CSV dimensions and partition counts were verified,
  but individual saved values were not exhaustively compared.
- Predictive performance has not yet been evaluated.

## Reproducibility

Run from the project root:

python src/feature_engineering.py

## Next Steps

- Calculate isoelectric point.
- Calculate instability index.
- Calculate aliphatic index.
- Calculate charged amino acid composition.
- Investigate relationships between biochemical features
  and protein melting temperature.

## Phase II: Extended Biochemical Feature Engineering

### Objective

Expand the original 24-feature dataset to 31 biochemical
features to better characterize protein physicochemical
properties and investigate their potential relationships
with protein thermostability.

### Additional Features

| Feature | Description |
|---|---|
| Isoelectric point | Estimated pH at which net protein charge is zero |
| Instability index | Empirical sequence-based stability descriptor |
| Aliphatic index | Weighted composition of A, V, I, and L |
| Basic residue percentage | Combined percentage of K, R, and H |
| Acidic residue percentage | Combined percentage of D and E |
| Charged residue percentage | Sum of basic and acidic residue percentages |
| Charge composition difference | Basic minus acidic residue percentage |

### Methodology

The existing extract_features() function was expanded
using Biopython and previously calculated amino acid
composition values.

The expanded function was applied to all 27,866
protein observations using Pandas.

### Results

- Protein observations: 27,866
- Biochemical features: 31
- Total numerical feature values: 863,846
- Missing feature values: 0
- Combined dataset dimensions: (27866, 36)
- Quality-control checks passed: 16/16
- Training observations: 22,322
- Validation observations: 2,417
- Testing observations: 3,127

### Quality Control

All existing validation checks were retained.

Additional checks verified valid feature ranges,
finite instability index values, and mathematical
consistency between charged residue composition
and charge composition difference.

### Output

data/processed/meltome_features_extended.csv

The original 24-feature dataset was preserved
for future comparative model evaluation.

### Limitations

- Biochemical descriptors do not directly measure
  protein thermostability.
- Biopython's default isoelectric point calculation
  uses bounded numerical searching.
- The instability index is not a direct measure
  of thermal stability.
- Charged residue composition does not represent
  actual net charge at a specific pH.
- Several engineered features are mathematically
  dependent on amino acid composition.
- Validation checks do not guarantee predictive
  performance or complete numerical accuracy.
- CSV export dimensions and partition counts were
  verified, but individual exported values were
  not exhaustively compared.

### Next Steps

Investigate correlations between biochemical
features and experimentally measured melting
temperatures using the training partition.