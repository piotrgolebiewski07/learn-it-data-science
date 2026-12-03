import numpy as np
import pandas as pd
import math


####################################
print("\n---", "Zadanie 1", "---")
####################################

# 1. wektor  zawierajaćy 1000 wylosowanych liczb
rng = np.random.default_rng(seed=42)
x = rng.normal(loc=50, scale=10, size=1000)

_erf_vec = np.vectorize(math.erf)


def normal_cdf(x, mu, sigma):
    return 0.5 * (1.0 + _erf_vec((x - mu) / (sigma * np.sqrt(2))))


def ascii_histogram(data, bins=30, height=10, label="Histogram"):
    counts, edges = np.histogram(data, bins=bins)
    max_count = counts.max() if counts.max() > 0 else 1
    scaled = np.round(counts / max_count * height).astype(int)
    print(f"\n{label} (max={max_count}):")
    for h in range(height, 0, -1):
        row = "".join("█" if s >= h else " " for s in scaled)
        print(f" {row}")
    print(" " + "─" * bins)
    print(f" {edges[0]:>5.1f}{' ' * (bins - 12)}{edges[-1]:>5.1f}")


# Obliczenie empirycznego i teoretycznego procentu w przedziale [40, 60]
emp_pct = ((x >= 40) & (x <= 60)).mean()
theo_pct = float(normal_cdf(60, 50, 10) - normal_cdf(40, 50, 10))

# Wyświetlenie histogramu, podpisu i wyników
ascii_histogram(x, bins=20, height=10, label="N(50,10)")
print(" |-[μ-σ]==[μ]==[μ+σ]-|")

print(f"\nEmpiryczny procent w:  {emp_pct * 100:.2f}%")
print(f"Teoretyczny procent (CDF):      {theo_pct * 100:.2f}%")

####################################
print("\n---", "Zadanie 2", "---")
####################################

_erf_vec = np.vectorize(math.erf) # funckja błedu Gaussa


def normal_cdf(x, mu, sigma):
    return 0.5 * (1.0 + _erf_vec((x - mu) / (sigma * np.sqrt(2))))

mu = 100
sigma = 15

# 1. P(X < 85) - lewy ogon (poniżej μ - 1σ)
p_lt_85 = float(normal_cdf(85, mu, sigma))

# 2. P(X > 120) - prawy ogon (dopełnienie do 1)
p_gt_120 = float(1.0 - normal_cdf(120, mu, sigma))

# 3. P(90 < X < 110) - przedział środkowy (różnica dystrybuant)
p_90_110 = float(normal_cdf(110, mu, sigma) - normal_cdf(90, mu, sigma))

print(f"P(X < 85)       = {p_lt_85:.4f} ({p_lt_85 * 100:.2f}%)")
print(f"P(X > 120)      = {p_gt_120:.4f} ({p_gt_120 * 100:.2f}%)")
print(f"P(90 < X < 110) = {p_90_110:.4f} ({p_90_110 * 100:.2f}%)")

print("\nInterpretacja:")
print(f"- P(X < 85) = {p_lt_85*100:.2f}%: wartość 85 leży dokładnie 1σ poniżej średniej (100 - 15), więc to szansa na wynik w lewym ogonie poza pierwszym odchyleniem.")
print(f"- P(X > 120) = {p_gt_120*100:.2f}%: szansa na wylosowanie wartości powyżej 120 (ponad +1.33σ od średniej).")
print(f"- P(90 < X < 110) = {p_90_110*100:.2f}%: niemal połowa wszystkich obserwacji mieści się w przedziale ±10 wokół średniej 100.")

####################################
print("\n---", "Zadanie 3", "---")
####################################

_erf_vec = np.vectorize(math.erf)


# --- Generator danych i funkcje z Przykładów 1 i 2 ---
def make_synthetic_flowers(seed=42):
    rng = np.random.default_rng(seed)
    n_per = 50
    means = np.array([
        [5.0, 3.4, 1.5, 0.25],  # A
        [5.9, 2.8, 4.3, 1.30],  # B
        [6.6, 3.0, 5.6, 2.00],  # C
    ])
    std = np.array([0.35, 0.35, 0.45, 0.30])
    X_parts = [rng.normal(loc=means[i], scale=std, size=(n_per, 4)) for i in range(3)]
    X = np.vstack(X_parts)
    y = np.repeat(["A", "B", "C"], n_per)
    return X, y


# współczynnika symetrii rozkłądu
def skewness(x):
    x = np.asarray(x, dtype=float)
    m = x.mean()
    s = x.std(ddof=0)
    return ((x - m) ** 3).mean() / (s ** 3)


def kurtosis_excess(x):
    x = np.asarray(x, dtype=float)
    m = x.mean()
    s = x.std(ddof=0)
    return ((x - m) ** 4).mean() / (s ** 4) - 3.0


def jarque_bera_manual(x):
    n = len(x)
    sk = skewness(x)
    ku = kurtosis_excess(x)
    jb = n / 6.0 * (sk ** 2 + (ku ** 2) / 4.0)
    p_value = math.exp(-jb / 2)
    return jb, p_value, sk, ku


def ascii_histogram(data, bins=20, height=8, label="Histogram"):
    counts, edges = np.histogram(data, bins=bins)
    max_count = counts.max() if counts.max() > 0 else 1
    scaled = np.round(counts / max_count * height).astype(int)
    print(f"\n{label} (max={max_count}):")
    for h in range(height, 0, -1):
        row = "".join("█" if s >= h else " " for s in scaled)
        print(f" {row}")
    print(" " + "─" * bins)
    print(f" {edges[0]:>5.1f}{' ' * (bins - 12)}{edges[-1]:>5.1f}")


def normal_cdf(z):
    return 0.5 * (1 + _erf_vec(z / np.sqrt(2)))


def normal_ppf(p, iterations=60):
    p = np.asarray(p)
    lo = np.full_like(p, -8.0, dtype=float)
    hi = np.full_like(p, 8.0, dtype=float)
    for _ in range(iterations):
        mid = (lo + hi) / 2
        cdf = normal_cdf(mid)
        lo = np.where(cdf < p, mid, lo)
        hi = np.where(cdf >= p, mid, hi)
    return (lo + hi) / 2


def ascii_qq_plot(data, name, rows=12, cols=40):
    n = len(data)
    sorted_data = np.sort(data)
    z_empirical = (sorted_data - sorted_data.mean()) / sorted_data.std(ddof=0)
    p = (np.arange(1, n + 1) - 0.5) / n
    z_theoretical = normal_ppf(p)
    x_min, x_max = z_theoretical.min(), z_theoretical.max()
    y_min, y_max = z_empirical.min(), z_empirical.max()
    y_range = max(y_max - y_min, 1e-9)
    x_range = max(x_max - x_min, 1e-9)
    grid = [[" "] * cols for _ in range(rows)]
    for xt, ye in zip(z_theoretical, z_empirical):
        col = int((xt - x_min) / x_range * (cols - 1))
        row = rows - 1 - int((ye - y_min) / y_range * (rows - 1))
        grid[row][col] = "*"
    for c in range(cols):
        xt = x_min + c / (cols - 1) * x_range
        row = rows - 1 - int((xt - y_min) / y_range * (rows - 1))
        if 0 <= row < rows and grid[row][c] == " ":
            grid[row][c] = "·"
    print(f"\nQ-Q plot: {name} (* = dane, · = idealna linia y=x)")
    for row in grid:
        print(" |" + "".join(row) + "|")
    print(" " + "─" * (cols + 2))
    print(f" kwantyle teoretyczne N(0,1): {x_min:+.2f} .. {x_max:+.2f}")


X, y = make_synthetic_flowers(seed=42)
sepal_all = X[:, 0]  # kolumna 0: sepal_length

# 1. Cała populacja (n=150)
jb_all, p_all, sk_all, ku_all = jarque_bera_manual(sepal_all)
print("=== CAŁA POPULACJA (n=150) ===")
print(f"JB = {jb_all:.4f}, p-value = {p_all:.4f}, skew = {sk_all:+.4f}, kurt = {ku_all:+.4f}")
print("Wniosek JB:", "normalny (p > 0.05)" if p_all > 0.05 else "nienormalny (p <= 0.05)")
ascii_histogram(sepal_all, bins=18, height=8, label="sepal_length - cała populacja")
ascii_qq_plot(sepal_all, "sepal_length - cała populacja")

# 2. Pojedynczy gatunek (np. gatunek A, n=50)
sepal_A = X[y == "A", 0]
jb_A, p_A, sk_A, ku_A = jarque_bera_manual(sepal_A)
print("\n=== POJEDYNCZY GATUNEK A (n=50) ===")
print(f"JB = {jb_A:.4f}, p-value = {p_A:.4f}, skew = {sk_A:+.4f}, kurt = {ku_A:+.4f}")
print("Wniosek JB:", "normalny (p > 0.05)" if p_A > 0.05 else "nienormalny (p <= 0.05)")
ascii_histogram(sepal_A, bins=12, height=8, label="sepal_length - gatunek A")
ascii_qq_plot(sepal_A, "sepal_length - gatunek A")

####################################
print("\n---", "Zadanie 4", "---")
####################################

_erf_vec = np.vectorize(math.erf)


def make_synthetic_flowers(seed=42):
    rng = np.random.default_rng(seed)
    n_per = 50
    means = np.array([
        [5.0, 3.4, 1.5, 0.25],  # A
        [5.9, 2.8, 4.3, 1.30],  # B
        [6.6, 3.0, 5.6, 2.00],  # C
    ])
    std = np.array([0.35, 0.35, 0.45, 0.30])
    X_parts = [rng.normal(loc=means[i], scale=std, size=(n_per, 4)) for i in range(3)]
    X = np.vstack(X_parts)
    y = np.repeat(["A", "B", "C"], n_per)
    return X, y


# korelacja
def pearson_corr(x, y):
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    xm, ym = x.mean(), y.mean()
    cov = ((x - xm) * (y - ym)).mean()
    return cov / (x.std(ddof=0) * y.std(ddof=0))


def corr_pvalue_approx(r, n):
    t = r * np.sqrt((n - 2) / max(1 - r ** 2, 1e-12))
    return 2 * (1 - 0.5 * (1 + float(_erf_vec(abs(t) / np.sqrt(2)))))

def ascii_scatter(x, y, title, rows=20, cols=60):
    x_min, x_max = x.min(), x.max()
    y_min, y_max = y.min(), y.max()
    x_range = max(x_max - x_min, 1e-9)
    y_range = max(y_max - y_min, 1e-9)
    grid = [[" "] * cols for _ in range(rows)]
    for xi, yi in zip(x, y):
        c = int((xi - x_min) / x_range * (cols - 1))
        r_ = rows - 1 - int((yi - y_min) / y_range * (rows - 1))
        if grid[r_][c] == " ":
            grid[r_][c] = "·"
        elif grid[r_][c] == "·":
            grid[r_][c] = "*"
        else:
            grid[r_][c] = "#"
    slope, intercept = np.polyfit(x, y, 1)
    for c in range(cols):
        xi = x_min + c / (cols - 1) * x_range
        yi = slope * xi + intercept
        r_ = rows - 1 - int((yi - y_min) / y_range * (rows - 1))
        if 0 <= r_ < rows and grid[r_][c] in (" ", "·"):
            grid[r_][c] = "─"
    print(f"\n{title}")
    print(f"y = {slope:.3f}·x + {intercept:.3f}")
    for row in grid:
        print(" |" + "".join(row) + "|")
    print(" " + "─" * (cols + 2))
    print(f" x: [{x_min:.2f}, {x_max:.2f}]  y: [{y_min:.2f}, {y_max:.2f}]")


X, _ = make_synthetic_flowers(seed=42)
petal_length = X[:, 2]  # kolumna 2
petal_width = X[:, 3]   # kolumna 3

# współczynnik Pearsona i p-value
r = pearson_corr(petal_length, petal_width)
p_val = corr_pvalue_approx(r, len(petal_length))

# ręczne współczynniki prostej regresji y = a*x + b (dla weryfikacji)
a = r * (petal_width.std(ddof=0) / petal_length.std(ddof=0))
b = petal_width.mean() - a * petal_length.mean()

# interpretacja siły i kierunku
strength = "silna" if abs(r) > 0.7 else ("umiarkowana" if abs(r) > 0.4 else "słaba")
direction = "dodatnia" if r > 0 else "ujemna"

print(f"Korelacja Pearsona r = {r:.4f}")
print(f"p-value ≈ {p_val:.2e}")
print(f"Regresja ręcznie: y = {a:.3f}·x + {b:.3f}")
print(f"Interpretacja: Korelacja {strength} {direction} (|r| > 0.7), istotna statystycznie (p < 0.05).")

# wykres rozrzutu z linią regresji
ascii_scatter(petal_length, petal_width, title="petal_length vs petal_width", rows=20, cols=60)

####################################
print("\n---", "Zadanie 5", "---")
####################################


def make_california_housing(n_samples=2000, seed=42):
    rng = np.random.default_rng(seed)
    MedInc = rng.lognormal(mean=1.2, sigma=0.5, size=n_samples)
    HouseAge = rng.integers(1, 53, size=n_samples).astype(float)
    AveRooms = 4.0 + 0.5 * MedInc + rng.normal(0, 0.8, size=n_samples)
    AveBedrms = 0.2 * AveRooms + rng.normal(0.2, 0.1, size=n_samples)
    Population = rng.lognormal(mean=7.0, sigma=0.8, size=n_samples)
    AveOccup = np.clip(rng.normal(3.0, 0.8, size=n_samples), 1.2, 8.0)
    Latitude = rng.uniform(32.5, 42.0, size=n_samples)
    Longitude = -124.3 + (42.0 - Latitude) * 0.95 + rng.normal(0, 0.8, size=n_samples)
    MedHouseVal = np.clip(
        0.45 * MedInc + 0.01 * HouseAge - 0.15 * (Latitude - 35.0) + rng.normal(0, 0.4, size=n_samples),
        0.5, 5.0
    )
    return pd.DataFrame({
        "MedInc": MedInc,
        "HouseAge": HouseAge,
        "AveRooms": AveRooms,
        "AveBedrms": AveBedrms,
        "Population": Population,
        "AveOccup": AveOccup,
        "Latitude": Latitude,
        "Longitude": Longitude,
        "MedHouseVal": MedHouseVal,
    })


# Heatmap
def ascii_heatmap(corr_matrix, labels):
    chars = " .:-=+*#%@"
    n = len(labels)
    short = [lbl[:7] for lbl in labels]
    print("\nMacierz korelacji (ASCII heatmap, skala |r| od ' ' do '@'):")
    header = " " * 9 + " ".join(f"{s:>7}" for s in short)
    print(header)
    for i in range(n):
        row_cells = []
        for j in range(n):
            val = corr_matrix[i, j]
            idx = min(int(abs(val) * (len(chars) - 1)), len(chars) - 1)
            sign = "-" if val < -0.05 else " "
            cell = f"{sign}{chars[idx] * 2} {val:+.2f}"
            row_cells.append(f"{cell:>7}")
        print(f"{short[i]:>7}: " + " ".join(row_cells))

# tworzy tabelę df z 2000 wierszami i 9 kolumnami
df = make_california_housing(n_samples=2000)

# macierz korelacji (bez kolumny targetu MedHouseVal)
features = [col for col in df.columns if col != "MedHouseVal"]
C = np.corrcoef(df.values.T)

# wyświetlenie ASCII heatmap dla całej tabeli
ascii_heatmap(C, labels=df.columns)

# wyznaczenie top-3 par o największym |r| (ignorujemy przekątną oraz target MedHouseVal)
target_idx = list(df.columns).index("MedHouseVal")
pairs = []
n_cols = len(df.columns)

for i in range(n_cols):
    for j in range(i + 1, n_cols):  # tylko górny trójkąt (unikamy przekątnej i duplikatów)
        if i == target_idx or j == target_idx:
            continue
        r_val = C[i, j]
        pairs.append((abs(r_val), r_val, df.columns[i], df.columns[j]))

# Sortowanie malejąco po wartości bezwzględnej |r|
pairs.sort(key=lambda item: item[0], reverse=True)

print("\n3 pary cech o najsilniejszej korelacji:")
for rank, (abs_r, r_val, col1, col2) in enumerate(pairs[:3], start=1):
    print(f"{rank}. {col1} <-> {col2}: r = {r_val:+.4f} (|r| = {abs_r:.4f})")

####################################
print("\n---", "Zadanie 6", "---")
####################################

_erf_vec = np.vectorize(math.erf)


def normal_cdf(x, mu=0, sigma=1):
    return 0.5 * (1.0 + _erf_vec((x - mu) / (sigma * np.sqrt(2))))


# Wczytanie danych Titanic i usunięcie braków wieku (NaN)
url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
df = pd.read_csv(url)
ages = df["Age"].dropna().values  # 714 pasażerów z podanym wiekiem

# Parametry próbki i hipotezy zerowej H0: μ = 30
mu_0 = 30.0
n = len(ages)
mean_age = ages.mean()
std_age = ages.std(ddof=1)  # ddof=1: nieobciążone odchylenie z próby (n-1 w mianowniku)
se = std_age / np.sqrt(n)   # błąd standardowy średniej (SE)

# Statystyka t i dwustronne p-value (aproksymacja normalna dla n > 30)
t_stat = (mean_age - mu_0) / se
p_value = 2.0 * (1.0 - float(normal_cdf(abs(t_stat), 0, 1)))

# 4. Wyniki i decyzja statystyczna
print(f"Liczba pasażerów z podanym wiekiem (n): {n}")
print(f"Średnia z próby (x̄):  {mean_age:.2f} lat")
print(f"Odchylenie std (s):    {std_age:.2f} lat")
print(f"Błąd standardowy (SE): {se:.4f}")
print(f"Statystyka t:          {t_stat:.4f}")
print(f"p-value:               {p_value:.4f}")

if p_value < 0.05:
    print("Wniosek: p < 0.05 -> Odrzucamy H₀ (średni wiek istotnie różni się od 30 lat).")
else:
    print("Wniosek: p >= 0.05 -> Brak podstaw do odrzucenia H₀ (średni wiek jest zgodny z 30 latami).")

# Wizualizacja pozycji x̄ względem μ₀ na osi ASCII
print("\nPozycja średniej z próby (x̄) względem hipotezy (μ₀):")
print(f" 29.0 ├───────[x̄ = {mean_age:.2f}]──[μ₀ = {mu_0:.2f}]───────┤ 31.0")

####################################
print("\n---", "Zadanie 7", "---")
####################################

url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
df = pd.read_csv(url)

df.columns = df.columns.str.lower()
df_clean = df.dropna(subset=["age"])
age_survived = df_clean[df_clean["survived"] == 1]["age"].to_numpy()
age_died = df_clean[df_clean["survived"] == 0]["age"].to_numpy()


def welch_t_test(a, b):
    n1, n2 = len(a), len(b)
    mean1, mean2 = np.mean(a), np.mean(b)
    var1, var2 = np.var(a, ddof=1), np.var(b, ddof=1)

    se = np.sqrt(var1 / n1 + var2 / n2)
    t_stat = (mean1 - mean2) / se

    df_welch = (var1 / n1 + var2 / n2) ** 2 / (
        (var1 / n1) ** 2 / (n1 - 1) + (var2 / n2) ** 2 / (n2 - 1)
    )
    return t_stat, df_welch


def permutation_pvalue(a, b, n_perm=2000, seed=42):
    rng = np.random.default_rng(seed)
    obs_diff = abs(np.mean(a) - np.mean(b))
    combined = np.concatenate([a, b])
    n1 = len(a)

    count = 0
    for _ in range(n_perm):
        perm = rng.permutation(combined)
        diff = abs(np.mean(perm[:n1]) - np.mean(perm[n1:]))
        if diff >= obs_diff:
            count += 1

    return count / n_perm


def cohens_d(a, b):
    n1, n2 = len(a), len(b)
    var1, var2 = np.var(a, ddof=1), np.var(b, ddof=1)
    s_pooled = np.sqrt(((n1 - 1) * var1 + (n2 - 1) * var2) / (n1 + n2 - 2))
    return (np.mean(a) - np.mean(b)) / s_pooled


def ascii_boxplot_two(a, b, label_a="Przeżyli (1)", label_b="Nie przeżyli (0)", width=50):
    all_vals = np.concatenate([a, b])
    g_min, g_max = np.min(all_vals), np.max(all_vals)

    def render_line(data, label):
        q0, q25, q50, q75, q100 = np.percentile(data, [0, 25, 50, 75, 100])
        pos = lambda v: int(round((v - g_min) / (g_max - g_min) * (width - 1)))

        p0, p25, p50, p75, p100 = pos(q0), pos(q25), pos(q50), pos(q75), pos(q100)
        line = [" "] * width

        for i in range(p0, p100 + 1):
            line[i] = "-"
        for i in range(p25, p75 + 1):
            line[i] = "="
        line[p0] = "|"
        line[p100] = "|"
        line[p25] = "["
        line[p75] = "]"
        line[p50] = "#"

        print(f"{label:<18} |{''.join(line)}| (med={q50:.1f}, mean={np.mean(data):.1f})")

    print(f"Skala wieku: {g_min:.1f} lat {' ' * (width - 16)} {g_max:.1f} lat")
    render_line(a, label_a)
    render_line(b, label_b)


t_stat, df_w = welch_t_test(age_survived, age_died)
p_val = permutation_pvalue(age_survived, age_died, n_perm=2000)
d_val = cohens_d(age_survived, age_died)

print("=== WYNIKI ANALIZY WIEKU (TITANIC) ===")
print(f"Przeżyli (n={len(age_survived)}):     średnia = {np.mean(age_survived):.2f}, SD = {np.std(age_survived, ddof=1):.2f}")
print(f"Nie przeżyli (n={len(age_died)}): średnia = {np.mean(age_died):.2f}, SD = {np.std(age_died, ddof=1):.2f}")
print(f"Różnica średnich:      {np.mean(age_survived) - np.mean(age_died):.2f} lat")
print(f"Welch's t:             {t_stat:.4f} (df = {df_w:.1f})")
print(f"Permutation p-value:   {p_val:.4f}")
print(f"Cohen's d:             {d_val:.4f}\n")

ascii_boxplot_two(age_survived, age_died)

####################################
print("\n---", "Zadanie 8", "---")
####################################


def chi2_test_manual(observed):
    O = np.asarray(observed, dtype=float)
    row_sums = O.sum(axis=1, keepdims=True)
    col_sums = O.sum(axis=0, keepdims=True)
    total = O.sum()
    E = (row_sums @ col_sums) / total
    chi2 = np.sum((O - E) ** 2 / E)
    r, c = O.shape
    df_chi = (r - 1) * (c - 1)
    cramers_v = np.sqrt(chi2 / (total * min(r - 1, c - 1)))
    return chi2, df_chi, cramers_v, E


def chi2_monte_carlo_pvalue(observed, n_sim=3000, seed=42):
    rng = np.random.default_rng(seed)
    O = np.asarray(observed, dtype=int)
    row_sums = O.sum(axis=1)
    col_sums = O.sum(axis=0)
    total = O.sum()

    E = np.outer(row_sums, col_sums) / total
    chi2_obs = np.sum((O - E) ** 2 / E)

    # Odtwarzamy wektory etykiet wierszy i kolumn do losowego tasowania
    rows = np.repeat(np.arange(len(row_sums)), row_sums)
    cols = np.repeat(np.arange(len(col_sums)), col_sums)
    r, c = O.shape

    count = 0
    for _ in range(n_sim):
        perm_cols = rng.permutation(cols)
        sim_table = np.zeros((r, c), dtype=int)
        np.add.at(sim_table, (rows, perm_cols), 1)
        chi2_sim = np.sum((sim_table - E) ** 2 / E)
        if chi2_sim >= chi2_obs:
            count += 1

    return count / n_sim


def ascii_stacked_bars(table, width=40):
    print("\nStacked bar chart — udział przeżycia w każdej klasie (0 = Zginęli, 1 = Przeżyli):")
    for idx, row in table.iterrows():
        total = row.sum()
        pcts = (row / total) * 100
        n0 = int(round(pcts.iloc[0] / 100 * width))
        n1 = width - n0
        bar = "░" * n0 + "█" * n1
        print(
            f"Klasa {idx:<2} (n={total:<3}): |{bar}| "
            f"Zginęli: {pcts.iloc[0]:5.1f}% | Przeżyli: {pcts.iloc[1]:5.1f}%"
        )


url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
df = pd.read_csv(url)

#  Tabela kontyngencji
ct = pd.crosstab(df["Pclass"], df["Survived"])
print("=== TABELA KONTYNGENCJI (Pclass vs Survived) ===")
print(ct)

# Obliczenia: chi-kwadrat, stopnie swobody, V Cramera oraz p-value Monte Carlo
chi2_stat, df_chi, v_cramer, expected = chi2_test_manual(ct.values)
p_mc = chi2_monte_carlo_pvalue(ct.values, n_sim=3000, seed=42)

print("\n=== WYNIKI TESTU CHI-KWADRAT ===")
print(f"Statystyka chi²:       {chi2_stat:.4f} (df = {df_chi})")
print(f"p-value (Monte Carlo): {p_mc:.4f}")
print(f"Cramer's V:            {v_cramer:.4f}")

# Wykres słupkowy
ascii_stacked_bars(ct)

print("\nWNIOSEK")
print(
    f"1. Ponieważ p-value = {p_mc:.4f} < 0.05 (chi² = {chi2_stat:.2f}), odrzucamy H0 — "
    "przeżycie na Titanicu ISTOTNIE statystycznie zależy od klasy podróży."
)
print(
    f"2. Cramer's V = {v_cramer:.2f} oznacza umiarkowaną siłę zależności: "
    "w 1. klasie przeżyło 63.0% pasażerów, a w 3. klasie tylko 24.2%."
)