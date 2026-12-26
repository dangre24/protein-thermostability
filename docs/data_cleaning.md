
# Data Cleaning and Preprocessing

## Dataset Source

FLIP Meltome benchmark, mixed split.

## Initial Dataset

- Observations: 27,951
- Columns: 4
- Unique protein sequences: 23,340
- Exact duplicate rows: 0
- Repeated sequence occurrences: 4,611

## Duplicate Sequence Analysis

Repeated protein sequences were retained because
identical sequences can have different experimentally
measured melting temperatures.

The most frequently occurring sequence had 11
measurements.

## Nonstandard Amino Acids

Two nonstandard sequence characters were identified:

- U (selenocysteine): 34 observations
- X (unknown amino acid): 51 observations

These 85 observations were excluded to ensure
compatibility with standard biochemical feature
calculations.

## Data Quality Verification

- Empty sequences: 0
- Invalid numerical targets: 0
- Minimum sequence length: 20 amino acids
- Maximum sequence length: 35,213 amino acids

## Data Leakage Prevention

The original training and validation partitions
shared 605 unique protein sequences, representing
25.46% of unique validation sequences.

The development dataset was repartitioned using
Scikit-learn GroupShuffleSplit.

Parameters:

- Group: protein sequence
- Validation group fraction: 0.10
- Random state: 42
- Number of splits: 1

Original test assignments were preserved for all
retained test observations.

## Final Dataset

- Total observations: 27,866
- Training observations: 22,322
- Validation observations: 2,417
- Testing observations: 3,127
- Total columns: 6
- Exact sequence overlap between partitions: 0

## Output

data/processed/meltome_cleaned.csv

## Limitations

- Similar but nonidentical sequences may still
  occur across partitions.
- Excluding selenocysteine limits biological coverage.
- Repeated measurements may reflect experimental
  variability or biological conditions.
- Seven original test observations were excluded.
  Results therefore represent a filtered benchmark.
- Extremely long sequences may present computational
  challenges during protein embedding generation.
