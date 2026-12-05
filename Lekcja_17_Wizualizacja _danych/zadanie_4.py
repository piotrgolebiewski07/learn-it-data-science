import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


print("Zadanie 4")

# wczytanie dataset iris
iris = sns.load_dataset('iris')

# utworzenie sitaki wykresów rozkładu
fig, axes = plt.subplots(figsize=(5, 5))

# scatter plot
sns.scatterplot(data=iris, x='sepal_length', y='petal_length', hue='species', ax=axes, alpha=0.6)

axes.set_title("Zależność między petal_length a sepal_length")
axes.set_xlabel("sepal_length")
axes.set_ylabel("petal_length")

plt.show()
