import matplotlib.pyplot as plt
import seaborn as sns


print("Zadanie 7")

# wczytanie datasetu tips
tips = sns.load_dataset('tips')

# utworzenie siatki wykresów rozkładu
fig, axes = plt.subplots(2,2, figsize=(8, 8))

# histogram
sns.histplot(tips, x='total_bill', ax=axes[0, 0], color='coral')

axes[0, 0].set_title("Rozkład kwoty rachunku")
axes[0, 0].set_xlabel("Kwota rachunku")
axes[0, 0].set_ylabel("Liczba rachunków")

# histogram
sns.histplot(tips, x='tip', ax=axes[0, 1], color='lightgreen')

axes[0, 1].set_title("Rozkład napiwków")
axes[0, 1].set_xlabel("Wysokość napiwku")
axes[0, 1].set_ylabel("Liczba napiwków")

# scatter
sns.scatterplot(data=tips, x='total_bill', y='tip', hue='time', palette='deep', ax=axes[1, 0])

axes[1, 0].set_title("Wysokość rachunku a wysokość napiwku")
axes[1, 0].set_xlabel("Wysokośc rachunku")
axes[1, 0].set_ylabel("Wysokośc napiwku")

# boxplot
sns.boxplot(data=tips, x='day', y='tip', hue='time', palette='Set3', ax=axes[1, 1])

axes[1, 1].set_title("Napiwki w zależności od dnia tygodnia")
axes[1, 1].set_xlabel("Dzień tygodnia")
axes[1, 1].set_ylabel("Wysokość napiwku")

plt.tight_layout()
plt.show()
