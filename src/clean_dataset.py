import pandas as pd  
from sklearn.model_selection import GroupShuffleSplit

df = pd.read_csv("data/raw/splits/mixed_split.csv")

print ("First 5 Observations:")
print (df.head())

print ("Dataset Dimensions:", df.shape)

duplicate_count = df.duplicated().sum()

print ("Exact Duplicate Rows:", duplicate_count)

duplicate_seq = df. duplicated(subset = ["sequence"])
duplicate_seq_count = duplicate_seq.sum()

print ("Repeated Sequences Occurances", duplicate_seq_count)

seq_counts = df["sequence"].value_counts()
print ("10 Most Frequently Occuring Protein Sequences:", seq_counts.head(10))

most_frequent_seq = seq_counts.index[0]
protein_records = df[df["sequence"] == most_frequent_seq]
print ("Measurements For The Most Frequent Sequence:")
print (protein_records[["target", "set", "validation"]])

train_sequences = set(df.loc[
    (df["set"] == "train") &
    (df["validation"] != True), "sequence"
])

validation_sequences = set(df.loc[
    (df["set"] == "train") &
    (df["validation"] == True), "sequence"
])

test_sequences = set(df.loc[
    df["set"] == "test", "sequence"
])

train_test_overlap = train_sequences.intersection(test_sequences)
train_val_overlap = train_sequences.intersection(validation_sequences)
val_test_overlap = validation_sequences.intersection(test_sequences)

print ("Training-testing overlap:", len(train_test_overlap))
print ("Training-validation overlap:", len(train_val_overlap))
print ("Validation-testing overlap:", len(val_test_overlap))

print("Unique training sequences:", len(train_sequences))
print("Unique validation sequences:", len(validation_sequences))
print("Unique testing sequences:", len(test_sequences))


tv_overlap_per = (len(train_val_overlap) / len(validation_sequences) * 100)
print ("Training Validation Overlap %:", tv_overlap_per)

standard_amino_acids = set("ACDEFGHIKLMNPQRSTVWY")
observed_amino_acids = set()
for sequence in df["sequence"]:
    observed_amino_acids.update(sequence)
print ("Observed Sequence Characters:")
print (sorted(observed_amino_acids))

nonstandard_amino_acids = observed_amino_acids.difference(
    standard_amino_acids
)
print ("Nonstandard Sequence Characters")
print (sorted(nonstandard_amino_acids))

contains_u = df["sequence"].str.contains("U")
contains_x = df["sequence"].str.contains("X")

print ("Observations Containing U", contains_u.sum())
print ("Observations Containing X", contains_x.sum())

tot_uorx = contains_u | contains_x
print ("Observations Containing U or X", tot_uorx.sum())

clean_df = df[~tot_uorx].copy()
print ("Original Dataset Dimensions:", df.shape)
print ("Filtered Dataset Dimensions:", clean_df.shape)
print ("Observations Excluded:", len(df) - len(clean_df))

clean_df["sequence_length"] = clean_df["sequence"].str.len()
print ("Sequence Length Statistics:")
print (clean_df["sequence_length"].describe())
print ("Empty Sequences:", (clean_df["sequence_length"] == 0).sum())

import numpy as np

invalid_targets = ~np.isfinite(clean_df["target"])

print ("Invalid Numerical Targets:", invalid_targets.sum())

development_df = clean_df[clean_df["set"] == "train"].copy()
test_df = clean_df[clean_df["set"] == "test"].copy()
print ("Development Observations:", len(development_df))
print ("Testing Observations:", len(test_df))

splitter = GroupShuffleSplit(
    n_splits = 1,
    test_size = 0.10,
    random_state = 42
)
train_indices, val_indices = next(
    splitter.split(
        development_df,
        groups = development_df["sequence"]
    )
)
new_train_df = development_df.iloc[train_indices].copy()
new_val_df = development_df.iloc[val_indices].copy()
print ("New Training Observations", len(new_train_df))
print ("New Validation Observation:", len(new_val_df))

new_train_seq = set(new_train_df["sequence"])
new_val_seq = set(new_val_df["sequence"])
new_test_seq = set(test_df["sequence"])

new_tv_overlap = new_train_seq.intersection(new_val_seq)
new_tt_overlap = new_train_seq.intersection(new_test_seq)
new_vt_overlap = new_val_seq.intersection(new_test_seq)

print ("Training-Validation Overlap:", len(new_tv_overlap))
print ("Training-Testing Overlap:", len(new_tt_overlap))
print ("Validatin-Testing Overlap:", len(new_vt_overlap))

new_train_df["partition"] = "train"
new_val_df["partition"] = "validation"
test_df["partition"] = "test"

final_df = pd.concat(
    [new_train_df, new_val_df, test_df],
    ignore_index = True
)
print ("Final Dataset Dimension:", final_df.shape)
print ("Final Parition Count:")
print (final_df["partition"].value_counts())

final_df.to_csv(
    "data/processed/meltome_cleaned.csv",
    index=False
)
print("Processed dataset successfully exported.")