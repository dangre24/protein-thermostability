# Traditional Machine Learning Model Comparison

## Objective

Train and compare four traditional machine learning regression models
against a mean baseline, using 31 biochemical sequence features to
predict protein melting temperature, and determine whether nonlinear
models capture signal that linear models cannot.

## Methodology

All models were trained exclusively on the training partition (22,322
observations, 31 predictors) and evaluated on the validation partition
(2,417 observations). The test partition was not accessed.

A shared partition function in `src/data_utils.py` constructs predictor
matrices and target vectors, ensuring identical feature handling across
all models. A consistent random seed of 42 was used where applicable.

| Model | Configuration |
|---|---|
| Baseline | DummyRegressor, mean strategy |
| Linear regression | Ordinary least squares, no regularization |
| Ridge regression | alpha = 1.0, within a StandardScaler pipeline |
| Random forest | 100 estimators, unrestricted depth |
| Gradient boosting | 100 estimators, learning rate 0.1, max depth 3 |

Ridge regression was fitted inside a scikit-learn Pipeline with
StandardScaler, because L2 regularization penalizes coefficient
magnitude and the biochemical features differ by several orders of
magnitude in scale. The pipeline ensures scaling parameters are learned
from training data only, preventing preprocessing leakage into
validation. Tree-based models are invariant to feature scaling and were
not scaled.

## Results

| Model | MAE (°C) | RMSE (°C) | R² |
|---|---:|---:|---:|
| Baseline (mean) | 7.051905 | 9.972350 | -0.001119 |
| Linear regression | 6.999874 | 9.130742 | 0.160728 |
| Ridge (alpha = 1.0) | 7.000748 | 9.131235 | 0.160637 |
| Random forest | 5.280703 | 7.269932 | 0.467951 |
| Gradient boosting | 5.521717 | 7.537808 | 0.428020 |

The baseline reproduced the Day 9 result exactly, confirming that the
full comparison is reproducible from the processed feature dataset.

## Interpretation

Linear regression improved mean absolute error over the baseline by only
0.052 °C (0.74%) while increasing R² from approximately zero to 0.161.
This divergence occurs because R² and RMSE are computed from squared
errors and are therefore dominated by large deviations, whereas MAE
weights all observations equally. Linear regression substantially
reduced large errors while barely improving typical predictions.

Ridge regression performed equivalently to ordinary least squares, with
an R² difference of 0.00009. This difference is far smaller than the
sampling uncertainty of a single validation partition and is not
interpreted as a performance difference. At alpha = 1.0 the
regularization penalty is negligible relative to the summed squared
error across 22,322 training observations. Ridge remains preferable for
coefficient interpretation, because six feature pairs exceed an absolute
Pearson correlation of 0.80, including sequence length and molecular
weight at 0.999432, which destabilizes unregularized coefficients.

Both tree-based models substantially outperformed both linear models.
Random forest achieved the lowest error, reducing mean absolute error by
1.771 °C (25.1%) relative to the baseline and raising R² to 0.468,
approximately 2.9 times the linear result. Tree-based models eliminated
36.6% of the squared error remaining after linear regression.

The principal finding is a separation between model classes rather than
between individual algorithms. Models restricted to linear combinations
of features achieved R² near 0.16, while models capable of representing
nonlinear relationships and feature interactions achieved R² between
0.43 and 0.47.

This supports the hypothesis raised during Day 8 correlation analysis.
Pearson and Spearman coefficients measure linear and monotonic
association respectively, and all individual feature correlations with
melting temperature were weak. The present results indicate that
predictive biochemical signal exists but is not expressible as a linear
combination of these features.

Gradient boosting underperformed random forest under default
hyperparameters. This is not interpreted as a property of the algorithm.
With max_depth = 3, each tree may combine at most three features, and at
a learning rate of 0.1 the ensemble applies a fraction of the available
corrective capacity. Gradient boosting was afforded substantially less
model capacity than random forest and is expected to benefit most from
hyperparameter optimization.

The difference between root mean squared error and mean absolute error
decreased monotonically across models, from 2.920 °C for the baseline to
2.131 °C for linear regression and 1.989 °C for random forest. Because
squared error penalizes large deviations disproportionately, this
indicates that successive improvements included better prediction of
proteins in the right-skewed upper tail of the melting temperature
distribution.

## Limitations

All reported metrics are validation estimates used for model selection
and are not unbiased estimates of generalization performance. Final
performance will be estimated once on the held-out test partition.

Validation metrics derive from a single partition of 2,417 observations
and carry sampling uncertainty. Differences between models smaller than
this uncertainty are not interpreted as meaningful.

Training performance was not evaluated, so the degree of overfitting in
the tree-based models is not yet quantified.

Day 4 partitioning removed exact sequence overlap between partitions,
but similar non-identical sequences may still span partitions. Tree-based
models can exploit near-duplicate sequences more readily than linear
models, so a portion of the observed tree-based improvement may reflect
sequence similarity rather than biochemical signal alone.

Repeated experimental measurements, organism-specific confounding, and
compositional constraints among derived features remain uncontrolled.

Model performance does not establish causal relationships between
biochemical features and thermostability.