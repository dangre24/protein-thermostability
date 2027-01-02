from transformers import AutoModel, AutoTokenizer
import torch
import pandas as pd
import numpy as np
import time


def embed_sequence(sequence, tokenizer, model, max_len=1022):
    chunks = []
    for i in range(0, len(sequence), max_len):
        chunks.append(sequence[i:i+max_len])

    chunk_vectors = []
    for chunk in chunks:
        inputs = tokenizer(chunk, return_tensors="pt")
        with torch.no_grad():
            outputs = model(**inputs)
        hidden = outputs.last_hidden_state      # (1, L+2, 320)
        trimmed = hidden[:, 1:-1, :]            # drop special tokens
        pooled = trimmed.mean(dim=1)[0]         # (320,)
        chunk_vectors.append(pooled)

    stacked = torch.stack(chunk_vectors)        # (n_chunks, 320)
    return stacked.mean(dim=0)                  # (320,)

df = pd.read_csv("data/processed/meltome_features_extended.csv")
model_name = "facebook/esm2_t6_8M_UR50D"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModel.from_pretrained(model_name)
model.eval()

train_df = df[df["partition"] == "train"]
first_train_seq = train_df["sequence"].iloc[0]
longest_idx = df["sequence_length"].idxmax()
longest_seq = df.loc[longest_idx, "sequence"]

embed_first = embed_sequence(first_train_seq, tokenizer, model)
embed_longest = embed_sequence(longest_seq, tokenizer, model)

print ("First sequence length:", len(first_train_seq))
print ("Longest sequence length:", len(longest_seq))
print ("First embedding shape:", embed_first.shape)
print ("Longest embedding shape:", embed_longest.shape)


all_sequences = df["sequence"].tolist()
results = []
start = time.perf_counter()
total = 0

for i, seq in enumerate(all_sequences):
    vector = embed_sequence(seq, tokenizer, model)
    results.append(vector)

    if i % 500 == 0:
        elapsed_min = (time.perf_counter() - start) / 60
        print (f"Processed {i} / {len(all_sequences)} ({elapsed_min:.1f}min)")
embeddings_array = torch.stack(results).numpy()
print ("Embeddings shape", embeddings_array.shape)
np.save("data/processed/esm2_embeddings.npy", embeddings_array)
print ("Total minutes:", (time.perf_counter() - start) / 60)
