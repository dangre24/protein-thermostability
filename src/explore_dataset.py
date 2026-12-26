import pandas as pd 
df = pd.read_csv("data/raw/splits/mixed_split.csv")
print (df.head())

print ("Dataset dimensions:")
print (df.shape)

print ("Column Names:")
print (df.columns)

print ("Data types:")
print (df.dtypes)

print("Missing Values:")
print (df.isna().sum())

print ("Dataset splits")
print (df["set"].value_counts())

print("Validation assignments:")
print (df["validation"].value_counts(dropna=False))

train_df = df[(df["set"] == "train") & (df["validation"] != True)]

print ("Training dimensions:")
print (train_df.shape)

print ("Training temperature statistics:")
print (train_df["target"].describe())

train_df = train_df.copy()
train_df["sequence_length"] = train_df["sequence"].str.len()

print ("Protein sequence length statistics:")
print (train_df["sequence_length"].describe())

print ("Updated training dimensions:")
print (train_df.shape)

print("Dataset partition verification:")

print(pd.crosstab(
    df["set"],
    df["validation"].fillna("Unassigned")
))