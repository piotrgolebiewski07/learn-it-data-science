import pandas as pd
import numpy as np
'''

####################################
print("\n---", "Zadanie 1", "---")
####################################

v1 = np.array([3, 4])
v2 = np.array([1, 2])

suma = v1 + v2
print(f"Suma: {suma}")

roznica = v1 - v2
print(f"Różnica: {roznica}")

dlugosc_v1 = np.linalg.norm(v1)
print(f"Długość wektora v1: {dlugosc_v1}")

dlugosc_v2 = np.linalg.norm(v2)
print(f"Długość wektora v2: {dlugosc_v2}")

dlugosc_suma = np.linalg.norm(suma)
print(f"Długość wektora v1+v2: {dlugosc_suma}")

dlugosc_roznica = np.linalg.norm(roznica)
print(f"Długość wektora v1-v2: {dlugosc_roznica}")


# Funkcja z sekcji 1 (do rysowania siatki ASCII)
def narysuj_wektory_2d(vektory_z_etykietami, xlim=(-1, 5), ylim=(-1, 5)):
    x_min, x_max = xlim
    y_min, y_max = ylim
    width = x_max - x_min + 1
    height = y_max - y_min + 1

    # Siatka (pusta)
    grid = [[' .' for _ in range(width)] for _ in range(height)]

    # Oś X i Y
    for row in range(height):
        y_val = y_max - row
        if y_val == 0:
            grid[row] = [' -' for _ in range(width)]
    for col in range(width):
        x_val = x_min + col
        for row in range(height):
            if x_val == 0:
                grid[row][col] = ' |' if grid[row][col] != ' -' else ' +'

    # Umieść symbol w punkcie (x, y)
    for vec, symbol in vektory_z_etykietami:
        x, y_c = int(vec[0]), int(vec[1])
        col = x - x_min
        row = y_max - y_c
        if 0 <= col < width and 0 <= row < height:
            grid[row][col] = f' {symbol}'

    print(f" y={y_max}" + ' ' * (width * 2 - 5) + f"y={y_min}")
    for row in range(height):
        y_val = y_max - row
        prefix = f"y={y_val:2d} |"
        print(prefix + ''.join(grid[row]))
    print(" " + ''.join(f"{x_min + c:2d}" for c in range(width)))
    print(f" (x={x_min} .. x={x_max})")

narysuj_wektory_2d(
    [(v1, 'A'), (v2, 'B'), (suma, 'S'), (roznica, 'R')],
    xlim=(-1, 5),
    ylim=(-1, 6)
)

# Tabela: label, współrzędne, długość L2
wektory = [
    ("v1 (A)", v1),
    ("v2 (B)", v2),
    ("v1 + v2 (S)", suma),
    ("v1 - v2 (R)", roznica),
]

print("\n" + "-" * 75)
print(f"{'Label':<14} | {'Współrzędne':<30} | {'Długość L2':>10}")
print("-" * 75)
for label, vec in wektory:
    norma = np.linalg.norm(vec)
    print(f"{label:<14} | {f'({vec[0]}, {vec[1]})':<30} | {norma:>10.2f}")
print("-" * 75)

####################################
print("\n---", "Zadanie 2", "---")
####################################


def make_synthetic_flowers(seed=42):
    """Generuje syntetyczny dataset kwiatów (150 × 4) z 3 gatunkami."""

    rng = np.random.default_rng(seed)
    n_per_class = 50
    centers = np.array([
        [5.0, 3.4, 1.5, 0.2], # Gatunek A
        [5.9, 2.8, 4.3, 1.3], # Gatunek B
        [6.6, 3.0, 5.6, 2.0], # Gatunek C
    ])
    stds = np.array([0.35, 0.35, 0.45, 0.25])
    X_list, y_list = [], []

    for i, center in enumerate(centers):
        X_list.append(rng.normal(loc=center, scale=stds, size=(n_per_class, 4)))
        y_list.append(np.full(n_per_class, i))
    X = np.vstack(X_list)
    y = np.concatenate(y_list)
    return X, y, ["sepal_length", "sepal_width", "petal_length", "petal_width"], ["A", "B", "C"]


# Wczytanie danych (syntetyczny odpowiednik Iris)
X, y, feature_names, target_names = make_synthetic_flowers(seed=42)

kol2 = X[:, 2]

# Normalizacja min-max
kol2_min = kol2.min(axis=0)
kol2_max = kol2.max(axis=0)
print(kol2_min)
print(kol2_max)

wynik = (kol2 - kol2_min) / (kol2_max - kol2_min)
print(f"Przed normalizacją:\n{kol2[:10]}")
print(f"Po normalizacji:\n{wynik[:10]}")

print(f"Wynik minimalny po: {min(wynik)}")
print(f"Wynik maksymalny po: {max(wynik)}")

####################################
print("\n---", "Zadanie 3", "---")
####################################

a = [1, 2, 3]
b = [4, 5, 6]

# iloczyn skalarny
dot_ab = np.dot(a, b)
print(f"Iloczyn skalarny: {dot_ab} ")

# normy (czyli długości) wektorów
norma_a = np.linalg.norm(a)
norma_b = np.linalg.norm(b)

print(f"Długośc wektora a: {norma_a:.3}")
print(f"Długośc wektora b: {norma_b:.3}")

cos_theta = dot_ab / (norma_a * norma_b)
theta_rad = np.arccos(cos_theta)
theta_deg = np.degrees(theta_rad)

print(f"Wartość cos(theta): {cos_theta:.2f}")
print(f"Kąt w rad: {theta_rad:.2f}")
print(f"Kąt w stopniach: {theta_deg:.2f}")

####################################
print("\n---", "Zadanie 4", "---")
####################################

macierz = np.arange(1,13).reshape(3, 4)
print(f"Wymiar macierzy:{macierz.shape}\n{macierz}\n")

macierz_t = np.transpose(macierz)
print(f"Wymiar macierzy transponowanej:{macierz_t.shape}\n{macierz_t}\n")

macierz_reshaped = macierz.reshape(2, 6)
print(f"Wymiar macierzy reshaped:{macierz_reshaped.shape}\n{macierz_reshaped}\n")

macierz_reshaped_t = macierz.reshape(6, 2)
print(f"Wymiar macierzy reshaped:{macierz_reshaped_t.shape}\n{macierz_reshaped_t}\n")

####################################
print("\n---", "Zadanie 5", "---")
####################################

# Macierz identycznosći

I = np.eye(5)
print(I)

D = np.diag([1, 2, 3, 4, 5])
print(D)

macierz_I_D = I @ D
print(macierz_I_D)

print(np.array_equal(D, macierz_I_D))

####################################
print("\n---", "Zadanie 6", "---")
####################################

v = [3, 4, 12, 0, -5]

norma_L1 = np.linalg.norm(v, ord=1) # Norma L1 (Manhattan, taxicab)
norma_L2 = np.linalg.norm(v, ord=2) # Norma L2 (euklidesowa)
norma_Linf = np.linalg.norm(v, ord=np.inf) # Norma L∞ (maksimum)
print(f"Wektor v: {v}")
print(f"Norma L1 (Manhattan): {norma_L1:.3f}")
print(f"Norma L2 (euklidesowa): {norma_L2:.3f}")
print(f"Norma L∞ (maksimum): {norma_Linf:.3f}")

# Normalizacja wektora do jednostkowej długości (L2=1)
v_normalized = v / norma_L2
norma_normalized = np.linalg.norm(v_normalized)
print(f"\nWektor znormalizowany: {v_normalized}")
print(f"Norma znormalizowanego: {norma_normalized:.10f}") # ≈ 1.0

####################################
print("\n---", "Zadanie 7", "---")
####################################


def make_synthetic_flowers(seed=42):
    rng = np.random.default_rng(seed)
    n_per_class = 50

    # 3 gatunki o różnych średnich parametrach (cm)
    centers = np.array([
        [5.0, 3.4, 1.5, 0.2],  # Gatunek A (małe płatki)
        [5.9, 2.8, 4.3, 1.3],  # Gatunek B (średnie płatki)
        [6.6, 3.0, 5.6, 2.0],  # Gatunek C (duże płatki)
    ])
    stds = np.array([0.35, 0.35, 0.45, 0.25])  # rozrzut per cecha
    X_list, y_list = [], []
    for class_idx, center in enumerate(centers):
        samples = rng.normal(loc=center, scale=stds, size=(n_per_class, 4))
        X_list.append(samples)
        y_list.append(np.full(n_per_class, class_idx))
    X = np.vstack(X_list)
    y = np.concatenate(y_list)

    feature_names = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width']
    target_names = np.array(['gatunek_A', 'gatunek_B', 'gatunek_C'])
    return X, y, feature_names, target_names


# Używamy syntetycznego datasetu z sekcji 1
X, y, feature_names, target_names = make_synthetic_flowers()

kwiat_0 = X[0] # Pierwsza obserwacja (gatunek A)
kwiat_ost = X[-1] # Obserwacja ostatnia

print(f"Kwiat 0 (gatunek {target_names[y[0]]}): {np.round(kwiat_0, 2)}")
print(f"Kwiat ostatni (gatunek {target_names[y[-1]]}): {np.round(kwiat_ost, 2)}")

# Różnica wektorów
roznica = kwiat_ost - kwiat_0
print(f"\nRóżnica (kwiat_ost - kwiat_0): {np.round(roznica, 2)}")

# Odległość euklidesowa (L2 norm różnicy)
odleglosc_L2 = np.linalg.norm(roznica)
print(f"Odległość euklidesowa (L2): {odleglosc_L2:.3f}")

# Odległość Manhattan (L1 norm różnicy)
odleglosc_L1 = np.linalg.norm(roznica, ord=1)
print(f"Odległość Manhattan (L1): {odleglosc_L1:.3f}")
'''
####################################
print("\n---", "Zadanie 8", "---")
####################################

rng = np.random.default_rng(0)
A = rng.standard_normal((4, 3)) # losuje liczby z rozkładu normalnego o średniej 0 i odchyleniu standardowym 1.
w = rng.standard_normal(3,)
print(f"Macierz A:\n{A}")
print(f"Wektor w:\n{w}")

# mnożenie macierzy
iloczyn_macierzy = A @ w

print(f"Wynik mnożenia macierzy A i wektora w:\n{iloczyn_macierzy}")
print(f"Shape A: {A.shape}")
print(f"Shape w: {w.shape}")
print(f"Shape iloczynu macierzy: {iloczyn_macierzy.shape}")

'''
Macierz A ma kształt (4, 3), czyli 4 wiersze i 3 kolumny, zaś wektor w ma kształt (3,), czyli zawiera 3 elementy.
Podczas mnożenia A @ w każdy wiersz macierzy A jest mnożony skalarnie przez wektor w.
W rezultacie otrzymujemy 4 wartości – po jednej dla każdego wiersza. Dlatego wynik ma kształt (4,).
Reguła: (m, k) @ (k,) -> (m,)'''

####################################
print("\n---", "Zadanie 9", "---")
####################################


def make_synthetic_flowers(seed=42):
    rng = np.random.default_rng(seed)
    n_per_class = 50

    # 3 gatunki o różnych średnich parametrach (cm)
    centers = np.array([
        [5.0, 3.4, 1.5, 0.2],  # Gatunek A (małe płatki)
        [5.9, 2.8, 4.3, 1.3],  # Gatunek B (średnie płatki)
        [6.6, 3.0, 5.6, 2.0],  # Gatunek C (duże płatki)
    ])
    stds = np.array([0.35, 0.35, 0.45, 0.25])  # rozrzut per cecha
    X_list, y_list = [], []
    for class_idx, center in enumerate(centers):
        samples = rng.normal(loc=center, scale=stds, size=(n_per_class, 4))
        X_list.append(samples)
        y_list.append(np.full(n_per_class, class_idx))
    X = np.vstack(X_list)
    y = np.concatenate(y_list)

    feature_names = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width']
    target_names = np.array(['gatunek_A', 'gatunek_B', 'gatunek_C'])
    return X, y, feature_names, target_names


X, y, feature_names, target_names = make_synthetic_flowers()

mean = X.mean(axis=0)
std = X.std(axis=0)
X_std = (X - mean) / std
print(f"Średnia po standaryzacji: {X_std.mean(axis=0)}")
print(f"Odchylenie po standaryzacji: {X_std.std(axis=0)}")

# maksymalny błąd odwracalnosći
X_restored = X_std * std + mean
print(f"Maksymalny błąd odwracalności: {np.abs(X_restored - X).max()}")

####################################
print("\n---", "Zadanie 10", "---")
####################################


def make_synthetic_flowers(seed=42):
    rng = np.random.default_rng(seed)
    n_per_class = 50

    # 3 gatunki o różnych średnich parametrach (cm)
    centers = np.array([
        [5.0, 3.4, 1.5, 0.2],  # Gatunek A (małe płatki)
        [5.9, 2.8, 4.3, 1.3],  # Gatunek B (średnie płatki)
        [6.6, 3.0, 5.6, 2.0],  # Gatunek C (duże płatki)
    ])
    stds = np.array([0.35, 0.35, 0.45, 0.25])  # rozrzut per cecha
    X_list, y_list = [], []
    for class_idx, center in enumerate(centers):
        samples = rng.normal(loc=center, scale=stds, size=(n_per_class, 4))
        X_list.append(samples)
        y_list.append(np.full(n_per_class, class_idx))
    X = np.vstack(X_list)
    y = np.concatenate(y_list)

    feature_names = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width']
    target_names = np.array(['gatunek_A', 'gatunek_B', 'gatunek_C'])
    return X, y, feature_names, target_names

X, y, feature_names, target_names = make_synthetic_flowers()
rng = np.random.default_rng(seed=42)
losowe_wyniki = rng.choice(150, size=10, replace=False)

macierz = np.empty((0,4))
for i in losowe_wyniki:
    macierz = np.concatenate((macierz, X[i].reshape(1, 4)), axis=0)
print(macierz)


def euclidean_distances_np(A, B):
    A = np.asarray(A)
    B = np.asarray(B)
    sq_a = (A ** 2).sum(axis=1).reshape(-1, 1)  # (n_a, 1)
    sq_b = (B ** 2).sum(axis=1).reshape(1, -1)  # (1, n_b)
    sq_dist = sq_a + sq_b - 2 * (A @ B.T)
    # Floating-point może dać maleńkie ujemne — przycinamy
    return np.sqrt(np.clip(sq_dist, 0, None))

macierz_odleglosci = euclidean_distances_np(macierz, macierz)

# sprawdzam czy na przekątnej są same zera
print(f"\nPobrana Przekątna: {np.diag(macierz_odleglosci)}\n") # pobieram przekątną macierzy
print(f"Macierz odległości: {np.round(macierz_odleglosci, 2)}")

# Tekstowa heatmapa macierzy odległości
znaki = ['·', '░', '▒', '▓', '█']

progi = np.quantile(macierz_odleglosci, [0.2, 0.4, 0.6, 0.8]) # obliczamy kwantyle, czli wartości dzilące nasz zbiór

print("\nHeatmapa odległości:\n")

for wiersz in macierz_odleglosci:
    linia = ""
    for wartosc in wiersz:
        poziom = np.searchsorted(progi, wartosc) # np.searchsorted() zwraca indeks przedziału, do którego przypisujemy wartość
        linia += znaki[poziom] + " "
    print(linia)


####################################
print("\n---", "Zadanie 11", "---")
####################################


def make_synthetic_flowers(seed=42):
    rng = np.random.default_rng(seed)
    n_per_class = 50

    # 3 gatunki o różnych średnich parametrach (cm)
    centers = np.array([
        [5.0, 3.4, 1.5, 0.2],  # Gatunek A (małe płatki)
        [5.9, 2.8, 4.3, 1.3],  # Gatunek B (średnie płatki)
        [6.6, 3.0, 5.6, 2.0],  # Gatunek C (duże płatki)
    ])
    stds = np.array([0.35, 0.35, 0.45, 0.25])  # rozrzut per cecha
    X_list, y_list = [], []
    for class_idx, center in enumerate(centers):
        samples = rng.normal(loc=center, scale=stds, size=(n_per_class, 4))
        X_list.append(samples)
        y_list.append(np.full(n_per_class, class_idx))
    X = np.vstack(X_list)
    y = np.concatenate(y_list)

    feature_names = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width']
    target_names = np.array(['gatunek_A', 'gatunek_B', 'gatunek_C'])
    return X, y, feature_names, target_names

X, y, feature_names, target_names = make_synthetic_flowers()

macierz_cov = np.cov(X, rowvar=False)
macierz_kor= np.corrcoef(X, rowvar=False)

features_name = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width']
df_cov = pd.DataFrame(macierz_cov, columns=features_name, index=features_name)
df_kor = pd.DataFrame(macierz_kor, columns=features_name, index=features_name)
print(f"Macierz kowariancji:\n{df_cov}\n")
print(f"Macierz korelacji:\n{df_kor}")

indeks = np.argmax(np.abs(macierz_kor - np.eye(4)))
wiersz, kolumna = np.unravel_index(indeks, macierz_kor.shape)


print("Indeksy pary cech:", wiersz, kolumna)
print("Nazwy cech:", feature_names[wiersz], feature_names[kolumna])
print("Współczynnik korelacji:", macierz_kor[wiersz, kolumna])

print("\nPierwsze 10 obserwacji dla najsilniej skorelowanych cech:")

for i in range(10):
    print(
        f"{feature_names[wiersz]}: {X[i, wiersz]:.2f} | "
        f"{feature_names[kolumna]}: {X[i, kolumna]:.2f}"
    )

# Korelacja jest dodatnia i bardzo silna.
# Oznacza to, że im większa długość płatka, tym zazwyczaj większa jego szerokość.

####################################
print("\n---", "Zadanie 12", "---")
####################################

rng = np.random.default_rng(seed=42)
w = rng.standard_normal(20)

 # lambda określa siłę regularyzacji, czyli jak mocno ograniczamy wagi modelu
lambda_sila = [0.01, 0.1, 1.0]
wyniki = []
for i in lambda_sila:
    w_lasso = np.sign(w) * np.maximum(np.abs(w) - i, 0)
    w_ridge = w / (1 + i)
    wagi_niezerowe = np.count_nonzero(w_lasso)
    dlugosc_l1 = np.linalg.norm(w_lasso, ord=1)
    dlugosc_l2 = np.linalg.norm(w_ridge) ** 2
    wyniki.append([i, wagi_niezerowe, dlugosc_l1, dlugosc_l2])

df = pd.DataFrame(wyniki, columns=['λ', 'non-zero L1', '||w_lasso||₁', '||w_ridge||₂²'])
print(df)

print("\nLiczba niezerowych wag dla L1:")

for wynik in wyniki:
    print(f"λ = {wynik[0]:<5} | {'█' * wynik[1]} {wynik[1]}")