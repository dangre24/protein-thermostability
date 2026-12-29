import pandas as pd  
import numpy as np  
df = pd.DataFrame({
    "molecular_weight": [15000, 25000, 32000],
    "aromaticity": [0.15, 0.25, 0.10],
    "hydrophobicity": [-0.5, 1.2, -1.8],
    "composition_total": [100, 100, 100]
})
print ("Valid Molecular Weights:", (df["molecular_weight"] > 0).all())
print ("Valid Aromaticity:", df["aromaticity"].between(0, 1).all())
print ("Valid Hydrophobicity:", df["hydrophobicity"].between(-4.5, 4.5).all())
print ("valid Composition:", np.isclose(df["composition_total"], 100).all())
print ("All Values Finite:", np.isfinite(df.to_numpy()).all())