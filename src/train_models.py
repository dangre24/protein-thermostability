import pandas as pd  
from data_utils import get_partition
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import numpy as np
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.dummy import DummyRegressor

df = pd.read_csv("data/processed/meltome_features_extended.csv")
X_train, y_train = get_partition(df,"train")
X_val, y_val = get_partition(df,"validation")


# ---------- Baseline Model ---------- #
baseline_model = DummyRegressor(strategy = "mean")
baseline_model.fit (X_train, y_train)
baseline_predictions = baseline_model.predict(X_val)

baseline_mae = mean_absolute_error(y_val, baseline_predictions)
baseline_mse = mean_squared_error(y_val, baseline_predictions)
baseline_rmse = np.sqrt(baseline_mse)
baseline_r2 = r2_score(y_val, baseline_predictions)

print ("Baseline MAE (°C)", baseline_mae)
print ("Baseline MSE (°C^2)", baseline_mse)
print ("Baseline RMSE (°C)", baseline_rmse)
print ("Baseline R^2 Score", baseline_r2)

baseline_train_predictions = baseline_model.predict(X_train)
baseline_train_r2 = r2_score(y_train, baseline_train_predictions)


# ---------- LINEAR MODEL ---------- #
linear_model = LinearRegression()
linear_model.fit(X_train, y_train)
linear_predictions = linear_model.predict(X_val)

linear_mae = mean_absolute_error(y_val, linear_predictions)
linear_mse = mean_squared_error(y_val, linear_predictions)
linear_rmse = np.sqrt(linear_mse)
linear_r2 = r2_score(y_val, linear_predictions)

print ("Linear MAE (°C)", linear_mae)
print ("Linear MSE (°C^2)", linear_mse)
print ("Linear RMSE (°C)", linear_rmse)
print ("Linear R^2 Score", linear_r2)

linear_train_predictions = linear_model.predict(X_train)
linear_train_r2 = r2_score(y_train, linear_train_predictions)


# ---------- Ridge Model ---------- #
ridge_model = Pipeline([
    ("scalar", StandardScaler()),
    ("ridge", Ridge(alpha = 1.0))
])

ridge_model.fit(X_train, y_train)
ridge_predictions = ridge_model.predict(X_val)

ridge_mae = mean_absolute_error(y_val, ridge_predictions)
ridge_mse = mean_squared_error(y_val, ridge_predictions)
ridge_rmse = np.sqrt(ridge_mse)
ridge_r2 = r2_score(y_val, ridge_predictions)

print ("Ridge MAE (°C)", ridge_mae)
print ("Ridge MSE (°C^2)", ridge_mse)
print ("Ridge RMSE (°C)", ridge_rmse)
print ("Ridge R^2 Score ", ridge_r2)

ridge_train_predictions = ridge_model.predict(X_train)
ridge_train_r2 = r2_score(y_train, ridge_train_predictions)


# ---------- Forest Model ---------- #
forest_model = RandomForestRegressor(
    n_estimators = 100,
    random_state = 42,
    n_jobs = -1
)
forest_model.fit(X_train, y_train)
forest_predictions = forest_model.predict(X_val)

forest_mae = mean_absolute_error(y_val, forest_predictions)
forest_mse = mean_squared_error(y_val, forest_predictions)
forest_rmse = np.sqrt(forest_mse)
forest_r2 = r2_score(y_val, forest_predictions)

print ("Forest MAE (°C)", forest_mae)
print ("Forest MSE (°C^2)", forest_mse)
print ("Forest RMSE (°C)", forest_rmse)
print ("Forest R^2 Score ", forest_r2)

forest_train_predictions = forest_model.predict(X_train)
forest_train_r2 = r2_score(y_train, forest_train_predictions)


# ---------- Boosting Model ---------- #
boosting_model = GradientBoostingRegressor(
    n_estimators = 100,
    learning_rate = 0.1,
    max_depth = 3,
    random_state = 42
)
boosting_model.fit(X_train, y_train)
boosting_predictions = boosting_model.predict(X_val)

boosting_mae = mean_absolute_error(y_val, boosting_predictions)
boosting_mse = mean_squared_error(y_val, boosting_predictions)
boosting_rmse = np.sqrt(boosting_mse)
boosting_r2 = r2_score(y_val, boosting_predictions)

print ("Boosting MAE (°C)", boosting_mae)
print ("Boosting MSE (°C^2)", boosting_mse)
print ("Boosting RMSE (°C)", boosting_rmse)
print ("Boosting R^2 Score ", boosting_r2)

boosting_train_predictions = boosting_model.predict(X_train)
boosting_train_r2 = r2_score(y_train, boosting_train_predictions)

# ---------- Comparison Table ---------- #
model_comparison = pd.DataFrame({
    "Model": ["Baseline (mean)", "Linear Regression", "Ridge (alpha=1.0)",
              "Random Forest", "Gradient Boosting"],
    "MAE_Celsius": [baseline_mae, linear_mae, ridge_mae, forest_mae, boosting_mae],
    "RMSE_Celsius": [baseline_rmse, linear_rmse, ridge_rmse, forest_rmse, boosting_rmse],
    "Train_R2": [baseline_train_r2, linear_train_r2, ridge_train_r2, forest_train_r2, boosting_train_r2],
    "Validation_R2": [baseline_r2, linear_r2, ridge_r2, forest_r2, boosting_r2]
})
print("Model Comparison (validation partition):")
print(model_comparison)
model_comparison.to_csv("results/tables/model_comparison_with_training.csv", index=False)
print("Model Comparison Exported Successfully")