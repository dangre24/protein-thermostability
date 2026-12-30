# Baseline Model Establishment

## Objective

Establish a non-informative baseline for protein melting temperature
prediction, against which all subsequent machine learning models will
be evaluated.

## Methodology

The problem was formulated as a supervised regression task. Protein
melting temperature in degrees Celsius was treated as a continuous
target variable, predicted from 31 numerical biochemical sequence
features.

Predictor matrices and target vectors were constructed for all three
partitions using a reusable partition function. Five non-predictor
columns were excluded from the feature matrices: sequence, target,
set, validation, and partition.

| Partition | Predictor matrix | Target vector |
|---|---|---|
| Training | (22322, 31) | (22322,) |
| Validation | (2417, 31) | (2417,) |
| Testing | (3127, 31) | (3127,) |

A scikit-learn DummyRegressor using the mean strategy was fitted
exclusively on the training partition and evaluated on the validation
partition. The test partition was not accessed.

The fitted baseline predicts the training mean melting temperature of
51.660037 °C for every protein, producing one unique predicted value
across all 2,417 validation observations. This value is identical to
the training mean reported during Day 5 exploratory data analysis,
confirming partition consistency.

## Results

| Metric | Value |
|---|---:|
| Mean absolute error | 7.051905 °C |
| Mean squared error | 99.447773 °C² |
| Root mean squared error | 9.972350 °C |
| R² | -0.001119 |

## Interpretation

The baseline establishes a minimum performance threshold. Any
subsequent model that does not improve upon a mean absolute error of
7.051905 °C has extracted no usable predictive signal from the
biochemical feature set.

R² is slightly negative because the model predicts the training mean
while being evaluated against the validation partition, whose mean
differs marginally. Since the arithmetic mean minimizes squared error
for a given dataset, predicting any other constant necessarily yields
R² below zero. This result is expected and does not indicate an
implementation error.

Root mean squared error exceeds mean absolute error by 2.920445 °C.
Because squared error penalizes large deviations disproportionately,
this gap reflects the right-skewed melting temperature distribution
identified during exploratory data analysis, in which thermostable
proteins extend to 98.900156 °C while the training median is
49.388035 °C. The baseline incurs large errors on these observations.
This gap will be monitored as a diagnostic: a model that reduces mean
absolute error while widening the gap is improving on typical
proteins at the expense of thermostable ones.

## Limitations

The baseline uses no sequence information and is not a scientific
model of thermostability. It functions solely as a reference point.

Validation metrics are estimates derived from a single partition and
carry sampling uncertainty. Differences between models smaller than
this uncertainty should not be interpreted as meaningful.

R² quantifies proportional reduction in squared error relative to a
mean predictor. It is not a measure of classification accuracy.
