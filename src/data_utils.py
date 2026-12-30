import pandas as pd


def get_partition(df, partition_name):
    subset = df[df["partition"] == partition_name]
    X = subset.drop(columns=["sequence", "target", "set", "validation", "partition"])
    y = subset["target"]
    return X, y
