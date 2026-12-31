# Hyperparameter Optimization and Overfitting Analysis

## Objective

Quantify overfitting in the Day 10 models, optimize hyperparameters on the
validation partition, and determine whether model tuning can improve
predictive performance beyond the Day 10 result.

## Methodology

All models were trained exclusively on the training partition (22,322
observations, 31 predictors) and evaluated on the validation partition
(2,417 observations). The test partition was not accessed. A random seed
of 42 was used throughout.

Training-set performance was evaluated for all Day 10 models to quantify
the generalization gap, defined as training R² minus validation R².

Four hyperparameter sweeps were performed:

| Sweep | Model | Values |
|---|---|---|
| Tree depth | Random forest | 5, 10, 15, 20, unrestricted |
| Tree depth | HistGradientBoosting | 3, 5, 7, unrestricted |
| Leaf count | HistGradientBoosting | 31, 63, 127, 255, 511 |
| Regularization | Ridge | 0.1 to 10,000,000 by powers of ten |

HistGradientBoostingRegressor was introduced in place of
GradientBoostingRegressor because histogram-based split finding reduced
fitting time by approximately two orders of magnitude, making systematic
hyperparameter search feasible. Automatic early stopping was disabled so
that model capacity could be controlled explicitly.

## Results

### Generalization gaps, Day 10 models

| Model | Train R² | Validation R² | Gap |
|---|---:|---:|---:|
| Baseline | 0.000000 | -0.001119 | 0.001119 |
| Linear regression | 0.287163 | 0.160728 | 0.126435 |
| Ridge (alpha = 1.0) | 0.287158 | 0.160637 | 0.126520 |
| Random forest | 0.931247 | 0.467951 | 0.463295 |
| Gradient boosting | 0.559123 | 0.428020 | 0.131103 |

Random forest exhibited a large generalization gap, while gradient
boosting's gap was comparable to that of the linear models, indicating
that the Day 10 boosting configuration was capacity-limited rather than
overfitting.

### Random forest depth

| max_depth | Train R² | Validation R² | Validation MAE (°C) |
|---|---:|---:|---:|
| 5 | 0.513416 | 0.384632 | 5.672357 |
| 10 | 0.695172 | 0.443319 | 5.428784 |
| 15 | 0.816656 | 0.459832 | 5.350233 |
| 20 | 0.891605 | 0.465313 | 5.310656 |
| unrestricted | 0.931247 | 0.467951 | 5.280703 |

Validation performance increased monotonically with depth. Constraining
depth degraded performance at every level tested, and unrestricted trees
were retained.

### HistGradientBoosting leaf count

| max_leaf_nodes | Train R² | Validation R² | Validation MAE (°C) |
|---|---:|---:|---:|
| 31 | 0.773173 | 0.476577 | 5.280683 |
| 63 | 0.859431 | 0.477232 | 5.280392 |
| 127 | 0.928039 | 0.467063 | 5.308364 |
| 255 | 0.968854 | 0.475272 | 5.276075 |
| 511 | 0.979276 | 0.472336 | 5.267794 |

Training R² increased from 0.773 to 0.979 across a sixteen-fold increase
in model capacity, while validation R² varied by only 0.010 in no
consistent direction. The non-monotonic variation across this sweep
provides an empirical estimate of validation sampling noise of
approximately 0.010 R².

### Ridge regularization

| alpha | Train R² | Validation R² | Validation MAE (°C) |
|---|---:|---:|---:|
| 0.1 | 0.287163 | 0.160718 | 6.999975 |
| 1.0 | 0.287158 | 0.160637 | 7.000748 |
| 10.0 | 0.287054 | 0.160216 | 7.003638 |
| 100.0 | 0.286907 | 0.160149 | 7.003425 |
| 1,000.0 | 0.286576 | 0.163186 | 6.981516 |
| 10,000.0 | 0.273667 | 0.173219 | 6.855913 |
| 100,000.0 | 0.161001 | 0.117626 | 6.747086 |
| 1,000,000.0 | 0.030489 | 0.022866 | 6.970619 |
| 10,000,000.0 | 0.003348 | 0.001543 | 7.042612 |

Ridge regularization produced a clear optimum at alpha = 10,000, with
validation R² improving from 0.160718 to 0.173219, an increase exceeding
the estimated sampling noise. At alpha = 10,000,000 the model converged
to the mean baseline (R² 0.001543, MAE 7.042612 °C), the theoretical
limit of unbounded regularization.

### Final tuned comparison

| Model | Configuration | Train R² | Validation R² | Validation MAE (°C) |
|---|---|---:|---:|---:|
| Baseline (mean) | mean strategy | 0.000000 | -0.001119 | 7.051905 |
| Linear regression | OLS | 0.287163 | 0.160728 | 6.999874 |
| Ridge (tuned) | alpha = 10,000 | 0.273667 | 0.173219 | 6.855913 |
| Random forest (tuned) | unrestricted depth | 0.931247 | 0.467951 | 5.280703 |
| HistGradientBoosting (tuned) | 31 leaves, 200 iterations | 0.773173 | 0.476577 | 5.280683 |

## Interpretation

Hyperparameter optimization produced a validation R² improvement of
0.008626 over the Day 10 random forest, approximately two percent in
relative terms. Mean absolute error was unchanged to four decimal places.

Three independent capacity sweeps converged on validation R² of
approximately 0.47 from different directions. Models retaining 98% of
training variance generalized no better than models retaining 77%. This
indicates that predictive performance is limited by the information
content of the 31 biochemical features rather than by model capacity.

The generalization gap was found to be a diagnostic rather than an
optimization target. The random forest configuration with the smallest
gap (depth 5, gap 0.128785) produced the worst validation performance
of the sweep, while the configuration with the largest gap (unrestricted,
gap 0.463295) produced the best. Bagging provides implicit
regularization, so large individual-tree capacity does not translate into
harmful ensemble overfitting.

Ridge regularization improved linear model performance, contrary to the
expectation that linear models with 22,322 observations and 31 predictors
would have negligible variance to reduce. The improvement is attributable
to multicollinearity identified during Day 8 analysis, in which six
feature pairs exceeded an absolute Pearson correlation of 0.80, including
sequence length and molecular weight at 0.999432. Near-collinear
predictors produce unstable coefficient estimates regardless of sample
size, and L2 regularization directly constrains this instability.

Ridge validation MAE reached its minimum at alpha = 100,000 while
validation R² peaked at alpha = 10,000. Alpha = 10,000 was selected
because heavier shrinkage pulls predictions toward the training mean,
which reduces average error on typical proteins while worsening
prediction of the thermostable tail. Since the scientific objective
concerns thermostability specifically, the metric sensitive to large
deviations is the appropriate selection criterion.

## Limitations

Fourteen hyperparameter configurations were evaluated on a single
validation partition. Selecting the maximum across many configurations
introduces optimistic bias in the selected model's validation score.
Final performance will be estimated once on the held-out test partition.

Validation sampling noise was estimated at approximately 0.010 R².
Differences smaller than this are not interpreted.

The generalization gap observed in the linear models combines
collinearity-driven coefficient variance with any distribution difference
between partitions arising from grouped sequence splitting. These
components were not separated.

Sweeps varied one hyperparameter at a time. Interactions between
hyperparameters were not explored.

Gradient boosting results from Day 10 and HistGradientBoosting results
from Day 11 use different implementations and are not a controlled
comparison of tuning effects.