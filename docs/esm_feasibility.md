# Protein Language Model Feasibility Assessment

## Objective

Determine whether ESM-2 embeddings can be generated for the full Meltome
dataset on available hardware, select an appropriate model checkpoint,
and establish a strategy for sequences exceeding the model's context
limit.

## Background

Days 9 through 11 established that predictive performance plateaued at
validation R² of approximately 0.47 across three independent
hyperparameter sweeps spanning random forest depth, gradient boosting
depth, and gradient boosting leaf count. Models retaining 98% of
training variance generalized no better than models retaining 77%,
indicating that performance is limited by the information content of the
31 biochemical features rather than by model capacity.

ESM-2 is a transformer trained by masked language modeling on
approximately 250 million sequences from UniRef50. It received no
thermostability labels. Its internal representations encode
evolutionary and structural constraints learned from the prediction
task, and these representations provide an alternative numerical
description of the same sequences.

## Environment

PyTorch 2.16.0 and Transformers 5.27.1 were installed into the project
virtual environment. Hardware is an Apple Silicon MacBook with Metal
Performance Shaders available. All feasibility measurements were taken
on CPU.

## Sequence length analysis

ESM-2 was trained at a maximum context of 1,024 tokens, corresponding to
1,022 residues after accounting for the start and end tokens.

| Statistic | Training | Full dataset |
|---|---:|---:|
| Sequences | 22,322 | 27,866 |
| Mean length | 546.44 | 544.99 |
| Median length | 415 | 414 |
| 90th percentile | 1,042 | 1,038.5 |
| 99th percentile | 2,387.27 | 2,418.75 |
| 99.9th percentile | 5,282.28 | 5,194.85 |
| Maximum | 35,213 | 35,213 |
| Exceeding 1,022 residues | 2,335 | 2,896 (10.39%) |
| Exceeding 5,000 residues | 28 | 33 (0.118%) |
| Total residues | — | 15,186,748 |

The ten longest sequences in the full dataset are 35,213, 18,562,
18,141, 8,797, 8,545, 7,570, 7,406, 7,355, 7,354 and 7,158 residues.

Transformer attention cost scales with the square of sequence length.
The longest sequence would require approximately 1.24 billion attention
entries per head per layer if processed whole, which is not tractable on
available memory.

## Long sequence strategy

Three options were considered.

Truncation at 1,022 residues would process 13,379,386 residues,
discarding 1,807,362 residues, or 11.9% of all sequence data. Most of
the longest sequences would be lost.

Exclusion of sequences above 1,022 residues would remove 10.39% of the
dataset. This was rejected because sequence length correlates with
melting temperature (Pearson -0.135797, Day 5), so exclusion would
introduce non-random bias with respect to the target variable.

Chunking into non-overlapping windows of at most 1,022 residues, with
mean pooling across windows, processes all 15,186,748 residues at a
13.5% computational cost relative to truncation. Chunking also converts
the quadratic attention cost into a linear one: the longest sequence
requires 35 windows totaling approximately 36.6 million attention
entries rather than 1.24 billion, a 34-fold reduction.

Chunking was selected.

## Runtime measurement

A random sample of 50 training sequences at or below 1,022 residues
(random_state = 42) totaling 20,608 residues was embedded on CPU after
an untimed warm-up pass.

| Measurement | Value |
|---|---:|
| Elapsed time | 1.796041 s |
| Seconds per sequence | 0.035921 |
| Seconds per residue | 0.000087153 |
| Estimated full dataset | 0.368 hours (22 minutes) |
| Estimated with chunking | approximately 25 minutes |

Runtime was scaled by total residues rather than by sequence count,
because per-sequence cost varies with length and the length distribution
is right-skewed.

## Model selection

Scaling the measured per-residue rate by parameter count gives
approximate runtimes of 25 minutes for esm2_t6_8M, 1.8 hours for
esm2_t12_35M, 7.8 hours for esm2_t30_150M and 33.9 hours for
esm2_t33_650M.

The 8M checkpoint, producing 320-dimensional embeddings, was selected
for initial embedding generation. It is the smallest model capable of
answering whether learned representations outperform biochemical
features, and its runtime permits re-running the full pipeline if
required. Larger checkpoints remain feasible as a follow-up.

## Verification

A single 152-residue training sequence was embedded successfully,
producing a tensor of shape (1, 154, 320), consistent with one sequence,
152 residues plus two special tokens, and 320 embedding dimensions.

The EsmModel load report indicates that the masked language modeling
head is unused and that the pooler layer is randomly initialized.
Pooler output must therefore not be used. Embeddings will be derived
from last_hidden_state with explicit mean pooling.

## Limitations

Runtime was measured on sequences at or below 1,022 residues and
extrapolated linearly by residue count. Chunking overhead, tokenization
of longer sequences, and disk writes are not included, so the estimate
is a lower bound.

The 8M checkpoint is the smallest ESM-2 model. Larger checkpoints
generally produce stronger representations, so results obtained with
this model may understate what protein language model embeddings can
achieve.

Mean pooling across residues and across chunks discards positional
information. No alternative pooling strategy was evaluated.

Embedding dimensions are not individually interpretable. Any performance
gain over biochemical features is accompanied by a loss of mechanistic
explanation.