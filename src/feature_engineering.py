from Bio.SeqUtils.ProtParam import ProteinAnalysis
import pandas as pd
import numpy as np


def extract_features(sequence):
    protein = ProteinAnalysis(sequence)
    features = {}
    features["sequence_length"] = len(sequence)
    features["molecular_weight"] = protein.molecular_weight()
    features["hydrophobicity"] = protein.gravy()
    features["aromaticity"] = protein.aromaticity()

    amino_acid_counts = protein.count_amino_acids()
    for amino_acid, count in amino_acid_counts.items():
        percentage = (count / len(sequence)) * 100
        features[f"AA_{amino_acid}"] = percentage
    return features

df = pd.read_csv("data/processed/meltome_cleaned.csv")
print ("First 5 Observations", df.head())
print ("Dataset Dimensions:", df.shape)

first_sequence = df["sequence"].iloc[0]
first_features = extract_features(first_sequence)
print ("First Protein Features:", first_features)
print ("First Protein Sequence Length:", first_features["sequence_length"])
print ("First Protein Molecular Weight:", first_features["molecular_weight"])
print ("First Protein Hydrophobicity:", first_features["hydrophobicity"])
print ("First Protein Aromaticity:", first_features["aromaticity"])
print ("First Protein Total Number of Features:", len(first_features))

feature_series = df["sequence"].apply(extract_features)
print ("Extended Features:")
print (feature_series.head())
print ("Data Type:", type(feature_series))
print ("Dimensions:", feature_series.shape)

feature_df = pd.DataFrame(
    feature_series.tolist(),
    index = feature_series.index
)
print ("Feature DataFrame:")
print (feature_df.head())
print ("Feature DataFrame Dimensions", feature_df.shape)
print ("Column Names:")
print (feature_df.columns)
miss_values = feature_df.isna()
print ("Number of Missing Values:", miss_values.sum().sum())
print ("Types of Data:")
print (feature_df.dtypes)

aa_columns = [
    column for column in feature_df.columns
    if column.startswith("AA_")
]
composition_totals = feature_df[aa_columns].sum(axis=1)
print ("Composition Totals:")
print (composition_totals.head())
print ("Composition Statistics:")
print (composition_totals.describe())

print ("All Values Finite:", np.isfinite(feature_df.to_numpy()).all())
print ("Valid Composition Totals:", np.allclose(composition_totals, 100))
print ("Seqquence Lengtsh Mathc:", feature_df["sequence_length"].equals(df["sequence_length"]))
print ("Row Indices Match:", feature_df.index.equals(df.index))
print ("Molecular Weight > 0:", (feature_df["molecular_weight"] > 0).all())
print ("Aromaticity Between 0 and 1:", feature_df["aromaticity"].between(0, 1).all())
print ("Hydrophobicity Between -4.5 and 4.5", feature_df["hydrophobicity"].between(-4.5, 4.5).all())

combined_df = pd.concat(
    [df, feature_df.drop(columns = ["sequence_length"])],
    axis = 1
)
print ("Combined DataFrame:")
print (combined_df.head())
print ("Combined Dimensions:", combined_df.shape)
print ("Combined Column Names:", combined_df.columns)
print ("Number of Observations in Each Partiton:", combined_df["partition"].value_counts())
print ("All Columns are Unique:", combined_df.columns.is_unique)

combined_df.to_csv(
    "data/processed/meltome_features.csv",
    index=False
)
print("Feature Dataset Successfully Exported")

saved_df = pd.read_csv("data/processed/meltome_features.csv")

print("Saved Dataset Dimensions:", saved_df.shape)
print("Saved Partition Counts:")
print(saved_df["partition"].value_counts())

print("Export Dimensions Match:",
      saved_df.shape == combined_df.shape)