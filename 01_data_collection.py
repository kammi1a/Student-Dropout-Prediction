
import pandas as pd
from ucimlrepo import fetch_ucirepo

dataset = fetch_ucirepo(id=697)

df = pd.concat(
    [dataset.data.features, dataset.data.targets],
    axis=1
)

print("Dataset shape:", df.shape)
print("\nFirst 5 rows:")
print(df.head())

print("\nColumn names:")
print(df.columns.tolist())

print("\nTarget distribution:")
print(df["Target"].value_counts())

df.to_csv("data/students_raw.csv", index=False)

print("\nDataset saved successfully!")
