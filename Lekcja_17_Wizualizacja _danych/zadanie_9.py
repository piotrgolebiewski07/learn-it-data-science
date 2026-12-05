import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd


# Wczytanie datasetu penguins
penguins = sns.load_dataset('penguins')

# Utworzenie siatki wykresów relacji
fig, axes = plt.subplots(2, 2, figsize=(10, 10))

# histogram z KDE (Kernel Density Estimation)
sns.histplot(data=penguins, x='body_mass_g', kde=True, ax=axes[0, 0], color='steelblue')

axes[0, 0].set_title('Rozkład masy ciała pingwinów')
axes[0, 0].set_xlabel('Waga')
axes[0, 0].set_ylabel('Ilość')

# scatter
sns.scatterplot(data=penguins, x='bill_length_mm', y='bill_depth_mm',
                hue='species', ax=axes[0, 1], palette='deep', alpha=0.7)

axes[0, 1].set_title('Porównanie długości dzioba i jego grubości')
axes[0, 1].set_xlabel("Długośc dzioba (mm)")
axes[0, 1].set_ylabel("Grubość dzioba (mm)")

# box plot
sns.boxplot(data=penguins, x='species', y='flipper_length_mm', ax=axes[1, 0], color="crimson")

axes[1, 0].set_title('Zależność długości płetw od gatunku')
axes[1, 0].set_xlabel('Gatunke pingwina')
axes[1, 0].set_ylabel('Długość płetw w mm')

# count plot
sns.countplot(data=penguins, x='species', hue='sex', ax=axes[1, 1], palette='Set2')

axes[1, 1].set_title('Liczebność według gatunku i płci')
axes[1, 1].set_xlabel('Gatunke, płeć')
axes[1, 1].set_ylabel('Liczebność')
axes[1, 1].set_ylim(0, 90)

plt.tight_layout()
plt.show()