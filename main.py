import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("datuak.csv")
df["Guztira"] = df["kantitatea"] * df["prezioa"]  # Zutabe berria
print(df.head())

df.plot(x="produktua", y="Guztira", kind="bar", legend=False)
plt.title("Erosketak guztira")
plt.ylabel("Guztira (€)")
plt.tight_layout()
plt.show()
