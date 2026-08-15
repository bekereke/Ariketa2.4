import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("datuak.csv")
df["Guztira"] = df["kantitatea"] * df["prezioa"]  # Zutabe berria
print(df.head())

df["Guztira"].plot(kind="bar")
plt.title("Erosketak guztira")
plt.tight_layout()
