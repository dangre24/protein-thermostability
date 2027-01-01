from transformers import AutoModel, AutoTokenizer
import torch
import pandas as pd
import numpy as np
import time


print ("MPS Is Available:", torch.backends.mps.is_available())
df = pd.read_csv("data/processed/meltome_features_extended.csv")
train_df = df[df["partition"] == "train"]
model_name = "facebook/esm2_t6_8M_UR50D"
first_sequence = train_df["sequence"].iloc[0]
print ("Length of First Sequence:", len(first_sequence))






tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModel.from_pretrained(model_name)
model.eval()


# ----- Training ----- #
seq_len = train_df["sequence_length"]
print ("Sequence Lengths:")
print (seq_len)

print ("Descriptives of Training Sequence Length:")
print (seq_len.describe())

print ("Percentiles of Training Sequence Length:")
print (seq_len.quantile([0.5, 0.9, 0.99, 0.999]))

print ("Number of Traing Sequences Above 1022 Residues:", (seq_len > 1022).sum())

# ----- Full Dataset ----- #
all_len = df["sequence_length"]
print ("Sequence Lengths (df):")
print (all_len)

print ("Descriptives of Sequence Length (df):")
print (all_len.describe())

print ("Percentiles of Sequence Length(df):")
print (all_len.quantile([0.5, 0.9, 0.99, 0.999]))

print ("Number of Sequences Above 1022 Residues (df):", (all_len > 1022).sum())
print ("Total Number of Residues in Full Dataset:", all_len.sum())

print ("Number of Sequences above 5000 Residues (training):", (seq_len > 5000).sum())
print ("Number of Sequences above 5000 Residues (df):", (all_len > 5000).sum())
print ("Ten Longest Sequences:")
print (all_len.nlargest(10))

print("Residues if truncated at 1022:", np.minimum(all_len, 1022).sum())



# ---------- Timing ---------- #
sample_df = train_df[seq_len <= 1022].sample(50, random_state=42)
sample_sequences = sample_df["sequence"].tolist()
sample_residues = sample_df["sequence_length"].sum()
print("Sample residues:", sample_residues)

# warm-up
warmup_inputs = tokenizer(sample_sequences[0], return_tensors="pt")
with torch.no_grad():
    model(**warmup_inputs)

# timed run
start = time.perf_counter()
for seq in sample_sequences:
    inputs = tokenizer(seq, return_tensors="pt")
    with torch.no_grad():
        outputs = model(**inputs)
elapsed = time.perf_counter() - start

seconds_per_residue = elapsed / sample_residues
estimated_hours = seconds_per_residue * 15186748 / 3600

print("Elapsed seconds:", elapsed)
print("Seconds per sequence:", elapsed / 50)
print("Seconds per residue:", seconds_per_residue)
print("Estimated hours for full dataset:", estimated_hours)