import pandas as pd   
import numpy as np  
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from data_utils import get_partition
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline



df = pd.read_csv("data/processed/meltome_features_extended.csv")
X_train, y_train = get_partition(df, "train")
X_val, y_val = get_partition(df, "validation")


# ---------- Random Forest ---------- #
depth_results = []
for depth in [5, 10, 15, 20, None]:
    model = RandomForestRegressor (
        n_estimators = 100,
        max_depth = depth,
        random_state = 42,
        n_jobs = -1
    )
    model.fit(X_train, y_train)
    train_r2 = r2_score(y_train, model.predict(X_train))
    val_r2 = r2_score(y_val, model.predict(X_val))
    val_mae = mean_absolute_error(y_val, model.predict(X_val))

    depth_results.append({
        "max_depth": str(depth),
        "train_r2": train_r2,
        "val_r2": val_r2,
        "gap": train_r2 - val_r2,
        "val_mae": val_mae
    })

    print (f"depth = {depth}  train_r2 = {train_r2:.4f}  val_r2 = {val_r2:.4f}  val_mae = {val_mae:.4f}")

depth_df = pd.DataFrame(depth_results)
print(depth_df)
depth_df.to_csv("results/tables/forest_depth_sweep.csv", index=False)

# ---------- Boost ---------- #
boost_results = []
for depth in [3, 5, 7, None]:
    model = HistGradientBoostingRegressor(
        max_iter = 200,
        learning_rate = 0.1,
        max_depth = depth,
        early_stopping = False,
        random_state = 42
    )
    model.fit(X_train, y_train)

    train_r2 = r2_score(y_train, model.predict(X_train))
    val_r2 = r2_score(y_val, model.predict(X_val))
    val_mae = mean_absolute_error(y_val, model.predict(X_val))

    boost_results.append({
        "max_depth": str(depth),
        "train_r2": train_r2,
        "val_r2": val_r2,
        "gap": train_r2 - val_r2,
        "val_mae": val_mae
    })

    print(f"depth={depth}  train_r2={train_r2:.4f}  val_r2={val_r2:.4f}  val_mae={val_mae:.4f}")
boost_df = pd.DataFrame(boost_results)
print (boost_df)
boost_df.to_csv("results/tables/boosting_depth_sweep.csv", index=False)

# ---------- Leaf ---------- #
leaf_results = []
for leaves in [31, 63, 127, 255, 511] :
    model = HistGradientBoostingRegressor(
        max_iter = 200,
        learning_rate = 0.1,
        max_depth = None,
        max_leaf_nodes = leaves,
        early_stopping = False,
        random_state = 42
    )

    model.fit(X_train, y_train)
    train_r2 = r2_score(y_train, model.predict(X_train))
    val_r2 = r2_score(y_val, model.predict(X_val))
    val_mae = mean_absolute_error(y_val, model.predict(X_val))

    leaf_results.append ({
        "max_leaf_nodes" : leaves,
        "train_r2": train_r2,
        "val_r2": val_r2,
        "gap": train_r2 - val_r2,
        "val_mae": val_mae
    })

    print(f"leaves={leaves}  train_r2={train_r2:.4f}  val_r2={val_r2:.4f}  val_mae={val_mae:.4f}")

leaf_df = pd.DataFrame(leaf_results)
print (leaf_df)
leaf_df.to_csv("results/tables/boosting_leaves_sweep.csv", index=False)

# ---------- Alpha ---------- #
alpha_results = []
for alpha in [0.1, 1.0, 10.0, 100.0, 1000.0, 10000.0, 100000.0, 1000000.0, 10000000.0]:
    model = Pipeline([("scaler", StandardScaler()), ("ridge", Ridge(alpha = alpha))])
    model.fit (X_train, y_train)
    train_r2 = r2_score(y_train, model.predict(X_train))
    val_r2 = r2_score(y_val, model.predict(X_val))
    val_mae = mean_absolute_error(y_val, model.predict(X_val))


    alpha_results.append ({
        "alpha" : alpha,
        "train_r2": train_r2,
        "val_r2": val_r2,
        "gap": train_r2 - val_r2,
        "val_mae": val_mae
    })



    print(f"alpha={alpha}  train_r2={train_r2:.4f}  val_r2={val_r2:.4f}  val_mae={val_mae:.4f}")

alpha_df = pd.DataFrame(alpha_results)
print (alpha_df)
alpha_df.to_csv("results/tables/ridge_alpha_sweep.csv", index=False)



# ---------- Tuned Comparison Dataframe ---------- #
tuned_comparison = pd.DataFrame({
    "Model": ["Baseline (mean)", "Linear Regression","Ridge (tuned)",
              "Random Forest (tuned)", "HistGradientBoosting (tuned)"],
    "Configuration": ["mean strategy", "OLS no penalty", "alpha = 10000",
                      "max_depth = None", "max_leaf_nodes = 31, max_iter = 200"],
    "Train_R2": [0.0, 0.287163, 0.273667, 0.931247, 0.773173],
    "Validation_R2": [-0.001119, 0.160728, 0.173219, 0.467951, 0.476577],
    "Validation_MAE":[7.051905, 6.999874, 6.855913, 5.280703, 5.280683]
})

print ("Tuned Model Comparison (validation partition)")
print (tuned_comparison)
tuned_comparison.to_csv("results/tables/tuned_model_comparison.csv", index = False)
print ("Tuned Model Comparison Exported Successfully")