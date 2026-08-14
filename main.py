import pandas as pd

df = pd.read_csv("datuak.csv")
print("Errenkadak:", len(df))
print("Zutabeak:", list(df.columns))
print(df.describe())
