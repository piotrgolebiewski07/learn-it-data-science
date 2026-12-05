import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


print("Zadanie 3")

# Konfiguracja stylu Seaborn
sns.set_theme(style='whitegrid', palette='husl')

# Wczytanie dataset titanic
titanic = sns.load_dataset('titanic')

# Wyliczenie średniej ceny biletu na klasę
srednia_cena = titanic.groupby('pclass', observed=False)['fare'].mean()
srednia_cena = pd.DataFrame(srednia_cena)

# utworzenie sitaki wykresów rozkładu
fig, axes = plt.subplots(figsize=(5, 5))

# histogram
sns.barplot(data=srednia_cena, x='pclass', y='fare', hue='pclass', dodge=False,  palette=['red', 'green', 'blue'], edgecolor="white", alpha=0.7, ax=axes)

for container in axes.containers:
    axes.bar_label(container, fmt='%.1f', fontsize=9)


axes.set_title("Histogram ze średnią ceną biletu")
axes.set_xlabel("Klasa")
axes.set_ylabel("Średnia wartość biletu")

plt.show()