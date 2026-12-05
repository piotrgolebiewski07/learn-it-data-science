import matplotlib.pyplot as plt
import seaborn as sns


print("Zadanie 6")

# wczytanie dataset titanic
iris = sns.load_dataset('iris')

# utworzenie sitaki wykresów rozkładu
fig, axes = plt.subplots(figsize=(5, 5))

# zliaczanie gatunkow
wynik = iris['species'].value_counts()


# wykres kołowy
axes.pie(wynik, labels=wynik.index, explode= [0.1, 0, 0], autopct='%1.1f%%')

axes.set_title("Proporcje gatunków iris")

plt.show()
