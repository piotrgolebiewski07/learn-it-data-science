import seaborn as sns
import matplotlib.pyplot as plt

# Wczytanie danych
tips = sns.load_dataset('tips')

# FacetGrid - histogramy
g = sns.FacetGrid(tips, col='time', row='smoker', height=4, aspect=1.2, margin_titles=True)
g.map_dataframe(sns.histplot, x='tip', kde=True, bins=15)
g.set_axis_labels('Napiwek($)', 'Liczba')
g.set_titles(col_template='{col_name}', row_template='{row_name}')
g.fig.suptitle('Rozkład napiwków: pora dnia × palacz', y=1.02, fontsize=14)
plt.show()
