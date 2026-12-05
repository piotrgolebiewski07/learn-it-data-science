import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator

# Dane symulowane
np.random.seed(42)
dates = pd.date_range('2025-01-01', periods=100)
price = 100 + np.cumsum(np.random.randn(100))
df = pd.DataFrame({'date': dates, 'price': price})

df['MA7'] = df['price'].rolling(window=7).mean()
df['MA21'] = df['price'].rolling(window=21).mean()

# Utworzenie wykresu z pełną kontrolą
fig, ax = plt.subplots(figsize=(12, 6))

# Rysowanie linii z markerami
ax.plot(dates, df['price'],
    color='orange', # kolor hex
    linewidth=2,
    linestyle='-',
    label='Cena akcji')
ax.plot(dates, df['MA7'],
    color='#2E86AB', # kolor hex
    linewidth=2.5,
    markersize=8,
    markerfacecolor='white',
    markeredgewidth=2,
    label='MA7')

ax.plot(dates, df['MA21'],
    color='#A23B72',
    linewidth=2.5,
    markersize=8,
    markerfacecolor='white',
    markeredgewidth=2,
    label='MA21')

# Wypełnienie obszaru między liniami
ax.fill_between(dates, df['MA7'], df['MA21'],
    alpha=0.2, color='green',
    label='Obszar MA7 > MA21')

# Tytuł i etykiety z formatowaniem
ax.set_title('Cena akcji ze średnimi kroczącymi', fontsize=16, fontweight='bold', pad=20)
ax.set_xlabel('Data', fontsize=12)
ax.set_ylabel('Cena', fontsize=12)

# Siatka - główna i pomocnicza
ax.grid(True, which='major', linestyle='-', alpha=0.3)
ax.yaxis.set_minor_locator(MultipleLocator(10))
ax.grid(True, which='minor', linestyle=':', alpha=0.2)

# Legenda z ramką
ax.legend(loc='upper left', frameon=True, fancybox=True, shadow=True)

plt.tight_layout()
plt.show()