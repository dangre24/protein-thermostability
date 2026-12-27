import pandas as pd  
import matplotlib.pyplot as plt  
import seaborn as sns  
df = pd.read_csv("data/processed/meltome_cleaned.csv")
train_df = df[df["partition"] == "train"]

print ("First 5 Observations")
print (train_df.head())

print("Training Dataset Dimensions:", train_df.shape)

melt_pt = train_df["target"]
print ("Melting Temperature:")
print (melt_pt.describe())

seq_len = train_df["sequence_length"]
print ("Sequence Length Statistics:")
print (seq_len.describe())

plt.figure(figsize= (10, 6))

sns.histplot(melt_pt, bins=50, kde=True)

plt.title ("Distribution of Protein Melting Temperatures")
plt.xlabel ("Melting Temperature °C")
plt.ylabel ("Frequency")

plt.axvline (
    melt_pt.mean(),
    color = "red",
    linestyle = "--",
    label = "Mean"
)
plt.axvline(
    melt_pt.median(),
    color = "orange",
    linestyle = "--",
    label = "Median"
)
plt.legend()

plt.tight_layout()

plt.savefig (
    "results/figures/melting_temp_distribution.png",
    dpi = 300,
    bbox_inches = "tight"
)


plt.figure(figsize= (10, 6))

sns.histplot(
    seq_len,
    bins=50,
    kde=True,
    log_scale=True
)

plt.title ("Distribution of Protein Sequence Lengths")
plt.xlabel ("Sequence Length (Amino Acids, Log Scale")
plt.ylabel ("Frequency")

plt.axvline (
    seq_len.mean(),
    color = "red",
    linestyle = "--",
    label = "Mean"
)
plt.axvline(
    seq_len.median(),
    color = "orange",
    linestyle = "--",
    label = "Median"
)
plt.legend()

plt.tight_layout()

plt.savefig (
    "results/figures/seq_len_distribution_log.png",
    dpi = 300,
    bbox_inches = "tight"
)

plt.figure(figsize = (10, 6))

sns.scatterplot(
    x = seq_len,
    y = melt_pt,
    alpha = 0.2,
    s = 10
)
plt.xscale ("log")
plt.title ("Protein Sequence Length vs Melting Temperature")
plt.xlabel ("Sequence Length (Amino Acids, Log Scale)")
plt.ylabel ("Melting Temperature (°C)")
plt.tight_layout ()

plt.savefig(
    "results/figures/length_vs_temperature.png",
    dpi = 300,
    bbox_inches = "tight"
)

pearson_corr = seq_len.corr(
    melt_pt,
    method = "pearson"
)
spearman_corr = seq_len.corr(
    melt_pt,
    method = "spearman"
)
print ("Pearson Correlation:", pearson_corr)
print ("Spearman Correlation:", spearman_corr)

r_squared = pearson_corr **2
variance_explained = r_squared *100
print ("R-Squared:", r_squared)
print ("Variance Explained (%):", variance_explained)

correlation_matrix = train_df[
    ["sequence_length", "target"]
].corr(method = "pearson")

print ("Correlation Matrix:")
print (correlation_matrix)

plt.figure(figsize = (8, 6))
sns.heatmap(
    correlation_matrix,
    annot = True,
    cmap = "coolwarm",
    vmin = -1,
    vmax = 1,
    fmt = ".3f"
)
plt.title ("Pearson Correlation Matrix")
plt.tight_layout()
plt.savefig(
    "results/figures/correlation_heatmap.png",
    dpi = 300,
    bbox_inches = "tight"
)




plt.show()