import pandas as pd  
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/processed/meltome_features_extended.csv")
train_df = df[df["partition"] == "train"]
print ("Full Dataset Dimensions:", df.shape)
print ("Training Dataset Dimension:", train_df.shape)

print(train_df.head())

target = train_df["target"]
feature_df = train_df.drop(columns = ["sequence", "target", "set", "validation", "partition"])
print ("Feature Dataset Dimensions:")
print (feature_df.shape)
print ("Feature Dataset Column Names:")
print (feature_df.columns)
print ("Target Dataset Diemnsions:")
print (target.shape)

pearson_corr = feature_df.corrwith(target, method = "pearson")
print ("Pearson Correlation Coefficients:",)
print (pearson_corr)
print ("Pearson Correlation Datset Dimentions:", pearson_corr.shape)

spearman_corr = feature_df.corrwith(target, method = "spearman")
print ("Spearman Correlation Coefficients:",)
print (spearman_corr)
print ("Spearman Correlation Datset Dimentions:", spearman_corr.shape)

correlation_df = pd.DataFrame({
    "Pearson": pearson_corr,
    "Spearman": spearman_corr,
    "Absolute_Pearson": pearson_corr.abs(),
    "Absolute_Spearman": spearman_corr.abs()
})

print ("Combined Dataset:")
print (correlation_df)
print ("Combined Datset Dimensions:", correlation_df.shape)
print(correlation_df.to_string())

pearson_ranked = correlation_df.sort_values(by="Absolute_Pearson", ascending = False)
spearman_ranked = correlation_df.sort_values(by="Absolute_Spearman", ascending = False)
print ("First 10 Observations of Pearson Ranked:")
print (pearson_ranked.head(10))
print ("First 10 Observations of Spearman Ranked:")
print (spearman_ranked.head(10))


correlation_df.to_csv("results/tables/feature_correlations.csv", index = True)
print ("Correlation Dataset Successfully Exported")
pearson_ranked.to_csv("results/tables/pearson_ranked.csv", index = True)
print ("Pearson Ranked Dataset Successfully Exported")
spearman_ranked.to_csv("results/tables/spearman_ranked.csv", index = True)
print ("Spearman Ranked Dataset Successfully Exported")

top_pearson = pearson_ranked.head(10)
top_pearson.index
top_pearson["Pearson"]


plt.figure(figsize = (10,7))
colors = ["steelblue" if value >= 0 else "indianred"
    for value in top_pearson["Pearson"]
]
plt.barh(top_pearson.index, top_pearson["Pearson"], color=colors)
plt.gca().invert_yaxis()
plt.axvline(x = 0, color = "black", linewidth = 1)
plt.xlim(-0.4, 0.4)
plt.title("Top 10 Biochemical Features Associated with Melting Temperature")
plt.xlabel ("Pearson Correlation Coefficient")
plt.ylabel ("Biochemical Feature")
plt.tight_layout()

plt.savefig (
    "results/figures/top_pearson_correlations.png",
    dpi = 300
)


top_spearman = spearman_ranked.head(10)
top_spearman.index
top_spearman["Spearman"]


plt.figure(figsize = (10,7))
colors = ["steelblue" if value >= 0 else "indianred"
    for value in top_spearman["Spearman"]
]
plt.barh(top_spearman.index, top_spearman["Spearman"], color=colors)
plt.gca().invert_yaxis()
plt.axvline(x = 0, color = "black", linewidth = 1)
plt.xlim(-0.4, 0.4)
plt.title("Top 10 Biochemical Features Associated with Melting Temperature")
plt.xlabel ("Spearman Correlation Coefficient")
plt.ylabel ("Biochemical Feature")
plt.tight_layout()

plt.savefig (
    "results/figures/top_spearman_correlations.png",
    dpi = 300
)

feature_corr_matrix = feature_df.corr(method = "pearson")
print ("Feature Correlation Matrix:")
print (feature_corr_matrix)
print ("Feature Correlation Matrix Dataset Dimensions:", feature_corr_matrix.shape)

plt.figure (figsize = (18, 15))
sns.heatmap(
    feature_corr_matrix,
    annot = False,
    cmap = "coolwarm",
    vmin = -1,
    vmax = 1,
    center = 0
)

plt.title("Pearson Correlation Matrix of Biochemical Features")
plt.tight_layout()
plt.savefig(
    "results/figures/biochemical_correlation_heatmap.png",
    dpi = 300
)

upper_triangle = feature_corr_matrix.where(
    np.triu(
        np.ones(feature_corr_matrix.shape),
        k =1 
    ).astype(bool)
)
print ("Upper Triangle:")
print (upper_triangle)

valid_pairs = upper_triangle.notna()
print ("Unique Feature Pairs:L", valid_pairs.sum().sum())

feature_pairs = upper_triangle.stack().dropna()
print ("Feature Pairs:")
print (feature_pairs.head())
print ("Feature Pair Dimensions:", feature_pairs.shape)

high_corr_pairs = feature_pairs[feature_pairs.abs() >= 0.80]
print ("Highly Correlated Feature Pairs:", high_corr_pairs)
print ("Total Number of Highly Correlated Feature Pairs:", len(high_corr_pairs))

high_corr_pairs.to_csv(
    "results/tables/highly_correlated_features.csv",
    index = True
)
print ("High Correlation Dataset Successfuly Exported")
feature_corr_matrix.to_csv(
    "results/tables/feature_correlation_matrix.csv",
    index = True
)
print ("Feature Correlation Dataset Successfuly Exported")














plt.show()
