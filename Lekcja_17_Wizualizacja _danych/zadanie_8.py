import matplotlib.pyplot as plt
import seaborn as sns


print("Zadanie 7")

# wczytanie datasetu tips
tips = sns.load_dataset('tips')

# utworzenie siatki wykresów rozkładu
fig, axes = plt.subplots(figsize=(8, 8))

# 3. Heatmap korelacji
# Najpierw obliczamy korelację dla zmiennych numerycznych
numeric_cols = tips.select_dtypes(include=['number']).columns # wybieramy kolumny numeryczne
correlation = tips[numeric_cols].corr() # obliczmay wpsółczynnik korelacji Pearsona
sns.heatmap(correlation, annot=True, cmap='coolwarm', center=0, fmt='.2f', square=True, linewidths=0.5)

# correlation – przekazuje obliczoną przed chwilą tabelę 3×3 do narysowania.
# annot=True – (annotations) wpisuje dokładne wartości liczbowe wewnątrz każdego kafelka
# cmap='RdBu_r' – ustawia paletę kolorów (colormap)
# center=0 – ustala, że wartość 0 (brak korelacji) ma być neutralnym kolorem środkowym, wartości dodatnie idą w ciepłe kolory (czerwony), a ujemne w zimne (niebieski).
# ax=axes[1, 0]
# fmt='.2f' – formatuje liczby w kafelkach do dokładnie 2 miejsc po przecinku (np. 0.68).
# square=True – wymusza, aby każdy kafelek był idealnym kwadratem, a nie prostokątem.
# linewidths=0.5 – dodaje cienkie białe linie oddzielające kafelki od siebie (poprawia czytelność)

axes.set_title('Macierz korelacji')

plt.tight_layout()
plt.show()