import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns


print("Zadanie 2")

rng = np.random.default_rng(seed=42)
dane = rng.normal(loc=0, scale=1, size=1000) # generuję 1000 liczb z rokłądu normalnego

fig, axes = plt.subplots(figsize=(10, 10)) # fig to przestrzeń, axes osie

sns.histplot(dane, bins=30, kde=True, color="steelblue", edgecolor="white", alpha=0.7, ax=axes)
axes.axvline(dane.mean(), color="red", linestyle="--", linewidth=2, label=f"Średnia = {dane.mean():.2f}")
# kde=True — dorysowuje gładką krzywą estymacji jądrowej gęstości, alpha przezroczystość
# axvline = axis vertical line - rysuje pionową linię przechodzącą przez cały wykres w punkcie x = dane.mean()

axes.set_title("Histogram z krzywą KDE")
axes.set_xlabel("Wartość")
axes.set_ylabel("Liczebność")
axes.legend()

plt.show()