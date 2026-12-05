import matplotlib.pyplot as plt
import numpy as np

print(f"Zadanie 1")

# Utworzenie figury i osi - preferowana metoda obiektowa
fig, ax = plt.subplots(figsize=(10, 6)) # figsize w calach (szerokość, wysokość)

# Przygotowanie danych
x = np.linspace(-10, 10, 100) # 100 punktów od 0 do 10
y = x ** 2 # funkcja kwadratowa

# Rysowanie na obiekcie ax (Axes)
ax.plot(x, y,
        color='blue', # kolor linii
        linewidth=2, # grubość linii
        linestyle='-', # styl: '-', '--', ':', '-.'
        label='Funkcja kw') # etykieta do legendy

# Dodanie tytułu i etykiet osi
ax.set_title('Funkcja kwadratowa', fontsize=14, fontweight='bold')
ax.set_xlabel('x', fontsize=12)
ax.set_ylabel('y = x² ', fontsize=12)

# Dodanie legendy
ax.legend(loc='upper right') # lokalizacja legendy

# Dodanie siatki
ax.grid(True, linestyle='--', alpha=0.7)

# Ustawienie limitów osi
ax.set_xlim(-10, 10)
ax.set_ylim(0, 20)

# Wyświetlenie wykresu
plt.tight_layout() # automatyczne dopasowanie marginesów
plt.show()