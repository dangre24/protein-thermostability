# ESM-2 Embedding Generation

## Objective

Generate fixed-length numerical representations of all 27,866 protein
sequences using ESM-2, handling sequences that exceed the model's
context limit without truncation or exclusion.

## Methodology

The esm2_t6_8M_UR50D checkpoint was loaded through the Hugging Face
transformers library and placed in evaluation mode. All forward passes
were executed within a torch.no_grad() context, since no gradients are
required for inference.

Embeddings were generated for every partition. An embedding is computed
from the amino acid sequence alone and does not involve the melting
temperature, so generating embeddings for the validation and test
partitions does not constitute label leakage. Test partition melting
temperatures remain unexamined.

### Chunking

Sequences were divided into non-overlapping windows of at most 1,022
residues, corresponding to the ESM-2 context limit of 1,024 tokens minus
the start and end tokens. Sequences at or below this length produce a
single window and follow the same code path.

### Pooling

For each window, the final hidden state was extracted with shape
(1, L+2, 320). The first and last positions were removed, since these
correspond to the tokenizer's start and end tokens and are not residues.
The remaining residue vectors were averaged along the residue axis,
producing one 320-dimensional vector per window.

Where a sequence produced multiple windows, the window vectors were
stacked and averaged, producing a single 320-dimensional vector per
protein regardless of sequence length.

The EsmModel pooler layer is randomly initialized when loading this
checkpoint and was therefore not used. All pooling was performed
explicitly on last_hidden_state.

### Verification

The function was validated on two sequences before the full run. A
152-residue training sequence produced a vector of shape (320,). The
longest sequence in the dataset, at 35,213 residues, required 35 windows
and also produced a vector of shape (320,), confirming that chunking
handles sequences 34 times longer than the model context without memory
failure.

## Results

| Measure | Value |
|---|---:|
| Sequences embedded | 27,866 |
| Embedding dimension | 320 |
| Output array shape | (27866, 320) |
| Sequences requiring chunking | 2,896 (10.39%) |
| Residues processed | 15,186,748 |
| Runtime | 25.92 minutes |
| Output file size | 35,668,608 bytes |

The output was saved as data/processed/esm2_embeddings.npy. Row order
corresponds exactly to the row order of
data/processed/meltome_features_extended.csv, which is the basis for
aligning embeddings with targets and partitions during modeling.

File size matches the expected 27,866 x 320 x 4 bytes for a float32
array plus the numpy header, confirming that no rows are missing.

The Day 12 feasibility estimate projected 25 minutes from a 50-sequence
sample scaled by total residue count. Actual runtime was 25.92 minutes,
a 3.7% error, supporting per-residue rather than per-sequence
extrapolation for workloads with right-skewed length distributions.

## Limitations

Mean pooling across residues discards positional information. All
residues contribute equally regardless of functional importance. No
alternative pooling strategy was evaluated.

Mean pooling across windows treats each window equally regardless of its
length, so a final short window contributes as much as a full one. For
the 2,896 chunked sequences this introduces a length-dependent weighting
that was not corrected.

Non-overlapping windows prevent the model from observing interactions
that span a window boundary. Overlapping windows would mitigate this at
additional computational cost and were not evaluated.

The esm2_t6_8M checkpoint is the smallest ESM-2 model. Larger
checkpoints generally produce stronger representations, so these
embeddings may understate achievable performance.

Embedding dimensions have no individual interpretation.