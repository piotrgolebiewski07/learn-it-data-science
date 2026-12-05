import matplotlib.pyplot as plt
import seaborn as sns


print("Zadanie 5")

# wczytanie dataset titanic
titanic = sns.load_dataset('titanic')

# utworzenie sitaki wykresów rozkładu
fig, axes = plt.subplots(figsize=(5, 5))

# box plot
sns.boxplot(data=titanic, x='pclass', y='age', hue='sex', hue_order=['male', 'female'],ax=axes, palette="Set2")

axes.set_title("Zależność wieku według klasy i płci")
axes.set_xlabel("klasa")
axes.set_ylabel("wiek")

legenda = axes.get_legend()
legenda.set_title('Płeć')
legenda.texts[0].set_text('Mężczyźni')
legenda.texts[1].set_text('Kobiety')

plt.show()
