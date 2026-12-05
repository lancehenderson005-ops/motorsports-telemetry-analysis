import pandas as pd

data = pd.read_csv("Data/lap9.csv", skiprows=14)
print(data.columns.tolist())
print(data.head())