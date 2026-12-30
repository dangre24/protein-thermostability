import pandas as pd  
from sklearn.dummy import DummyRegressor
import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


df = pd.read_csv("data/processed/meltome_features_extended.csv")
print ("Partition Counts:")
print (df["partition"].value_counts())


def get_partition(df, partition_name):
    subset = df[df["partition"] == partition_name]
    X = subset.drop(columns = ["sequence", "target", "set", "validation", "partition"])
    y = subset["target"]
    return X, y

X_train, y_train = get_partition(df, "train")
X_val, y_val = get_partition(df, "validation")
X_test, y_test = get_partition(df, "test")

print("X_train:", X_train.shape)
print("y_train:", y_train.shape)
print("X_val:", X_val.shape)
print("y_val:", y_val.shape)
print("X_test:", X_test.shape)
print("y_test:", y_test.shape)

baseline_model = DummyRegressor(strategy = "mean")
baseline_model.fit (X_train, y_train)
baseline_predictions = baseline_model.predict(X_val)
print ("Training mean:", y_train.mean())
print ("First 5 Baseline Predicitons:")
print (baseline_predictions[:5])
print ("Predictions Shape:", baseline_predictions.shape)
print ("Number of Unique Predictions:", len(set(baseline_predictions)))

baseline_mae = mean_absolute_error(y_val, baseline_predictions)
baseline_mse = mean_squared_error(y_val, baseline_predictions)
baseline_rmse = np.sqrt(baseline_mse)
baseliner_2 = r2_score(y_val, baseline_predictions)

print ("Baseline Mean Absolute Error (°C)", baseline_mae)
print ("Baseline Mean Squared Error (°C^2)", baseline_mse)
print ("Baseline Root Mean Squared Error (°C)", baseline_rmse)
print ("Baseline R^2 Value", baseliner_2)

baseline_results = pd.DataFrame({
    "Model": ["Baseline (mean)"],
    "MAE_Celsius": [baseline_mae],
    "MSE_Celsius_Squared": [baseline_mse],
    "RMSE_Celsius": [baseline_rmse],
    "R2": [baseliner_2]
})
print ("Baseline Results Dataset:")
print (baseline_results)
baseline_results.to_csv(
    "results/tables/baseline_results.csv",
    index = False
)
print ("Baseline Results Exported Successfully")