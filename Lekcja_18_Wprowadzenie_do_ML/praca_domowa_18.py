import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Główne moduły scikit-learn
from sklearn.linear_model import LogisticRegression, Ridge, LinearRegression
from sklearn.pipeline import Pipeline
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.datasets import load_iris, load_breast_cancer, make_classification, fetch_california_housing, \
    load_wine, make_blobs, load_digits
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score, learning_curve
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (accuracy_score, precision_score, recall_score, f1_score, confusion_matrix,
                             classification_report, roc_auc_score, roc_curve, mean_squared_error,
                             mean_absolute_error, r2_score)
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score, silhouette_samples

# ========================================
print("Zadanie 1")
# ========================================

iris = load_iris()
X, y = iris.data, iris.target

# Podział danych 80/20
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
print(f"Rozmiat zbioru treningowego: {X_train.shape[0]}")
print(f"Rozmiar zbioru testowego: {X_test.shape[0]}")

# Standaryzacja
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Trenowanie modelu
model = LogisticRegression(max_iter=1000, random_state=42)
model.fit(X_train_scaled, y_train)
print(f"Liczba iteracji: {model.n_iter_[0]}")

# Predykcja
y_pred = model.predict(X_test_scaled)

# Ocena modelu
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuraccy: {accuracy:.4f}")

# ========================================
print(f"\nZadanie 2")
# ========================================

wine = load_wine()
X, y = wine.data, wine.target

# Podział danych 80/20
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# Standaryzacja
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Trening 3 modeli
models = {
    'Logistic Regression': LogisticRegression(max_iter=1000, random_state=42),
    'DecisionTree': DecisionTreeClassifier(random_state=42),
    'KNN': KNeighborsClassifier(n_neighbors=5)
}

wyniki = {}

for name, model in models.items():
    model.fit(X_train_scaled, y_train)
    y_pred = model.predict(X_test_scaled)
    accuracy = accuracy_score(y_test, y_pred)
    wyniki[name] = round(accuracy, 2)

# Tabela
df = pd.DataFrame.from_dict(wyniki, orient='index', columns=['accuracy'])
print(df)

# ========================================
print(f"\nZadanie 3")
# ========================================

cancer = load_breast_cancer()
X = cancer.data
y = cancer.target

# Podział danych
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# trening modelu
model = RandomForestClassifier()
model.fit(X_train, y_train)

# predykcja
y_pred = model.predict(X_test)

# metryki podstawowe
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)

print(f"\nMetryki:")
print(f" Accuracy: {accuracy:.4f}")
print(f" Precision: {precision:.4f}")
print(f" Recall: {recall:.4f}")
print(f" F1-score: {f1:.4f}")

# confusion matrixc
cm = confusion_matrix(y_test, y_pred)
print(f"\nConfusion Matrix")
print(f" TN={cm[0,0]:3d} FP={cm[0,1]:3d}")
print(f" FN={cm[1,0]:3d} TP={cm[1,1]:3d}")

fig, ax = plt.subplots(figsize=(5, 4))
class_names = ['malignant', 'benign'] # złośliwy, łagodny
sns.heatmap(cm, annot=True, ax=ax, fmt='d', cmap='Blues', xticklabels=class_names, yticklabels=class_names)
ax.set_xlabel('Predicted')
ax.set_ylabel('Actual')
ax.set_title(f"Confusion Matrix")

plt.tight_layout()
plt.show()

# plt.subplots() – tworzy obszar wykresu.
# sns.heatmap() – rysuje macierz jako mapę kolorów.
# annot=True – wyświetla liczby w komórkach.
# fmt='d' – określa format liczb całkowitych.
# cmap='Blues' – wybiera niebieską paletę.
# xticklabels i yticklabels – ustawia etykiety klas.
# plt.show() – wyświetla wykres

# ========================================
print(f"\nZadanie 4")
# ========================================

house = fetch_california_housing()
X, y = house.data, house.target

# dzielę dane
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# standaryzuję
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# trenuję model
model = LinearRegression()
model.fit(X_train_scaled, y_train)

# predykcja
y_pred = model.predict(X_test_scaled)

# obliczam rmse i r2
mse = mean_squared_error(y_test, y_pred) # średni błąd kwadratowy (mocno karze za duże pomyłki)
rmse = np.sqrt(mse) # pierwiastek z mse - średni błąd modelu w jednostkach ceny
r2 = r2_score(y_test, y_pred) # współczynnik determinacji R² - jaki % zmienności cen wyjaśnia moedel (0-1)

print(f"RMSE: {rmse:.4f}")
print(f"R²: {r2:.4f}")

# wizualizacja
fig, axes = plt.subplots(figsize=(12, 8))

axes.scatter(y_test, y_pred, alpha=0.3, s=10) # rysuję wykres punktowy (rozrzutu) # s=10 określa mały rozmiar każdej kropki, aby tysiące punktów nie zlewały się w jedną plamę.
axes.plot([y.min(), y.max()], [y.min(), y.max()], 'r--', linewidth=2) # czerwona linia, któ apokazuje idealne przewidywania
axes.set_xlabel("Rzeczywista cena:")
axes.set_ylabel("Przewidziana cena:")
axes.set_title(f"Regresja liniowa California Housing - (R² = {r2:.3f})")
axes.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

# ========================================
print(f"\nZadanie 5")
# ========================================

# Generowanie syntetycznych danych klientów
np.random.seed(42)
X, y_true = make_blobs(
    n_samples=300, # Tworzymy 300 obserwacji, czyli klientów
    centers=3, # Tworzymy trzy skupiska
    random_state=42
)

print("="*60)
print("KLASTERYZACJA - Segmentacja klientów")
print("="*60)

# Standaryzacja
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Metoda łokcia (Elbow method) - wybór liczby klastrów - Zanim użyjemy K-Means, musimy zdecydować, na ile grup podzielić klientów
inertias = [] # tutaj będziemy zapisywać wartości Inertia.
silhouettes = [] # tutaj będziemy zapisywać wyniki Silhouette Score
K_range = range(2, 11)

for k in K_range:
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    kmeans.fit(X_scaled)
    inertias.append(kmeans.inertia_)
    silhouettes.append(silhouette_score(X_scaled, kmeans.labels_)) # Silhouette Score – druga miara

# Wizualizacja metody łokcia
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

axes[0].plot(K_range, inertias, 'bo-', linewidth=2, markersize=8) # Pokazuje zależność między liczbą klastrów a wartością Inertia
axes[0].set_xlabel('Liczba klastrów (k)')
axes[0].set_ylabel('Inertia (within-cluster sum of squares)')
axes[0].set_title('Metoda łokcia (Elbow Method)')
axes[0].grid(True, alpha=0.3)

axes[1].plot(K_range, silhouettes, 'go-', linewidth=2, markersize=8) # Pokazuje, jak zmienia się Silhouette Score wraz ze wzrostem liczby klastrów
axes[1].set_xlabel('Liczba klastrów (k)')
axes[1].set_ylabel('Silhouette Score')
axes[1].set_title('Silhouette Score vs liczba klastrów')
axes[1].grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

# Finalna klasteryzacja z k=3
k_optimal = 3
kmeans = KMeans(n_clusters=k_optimal, random_state=42, n_init=10)
clusters = kmeans.fit_predict(X_scaled) # fit_predict() wykonuje dwie czynności:

# Wizualizacja klastrów
fig, ax = plt.subplots(figsize=(10, 8))

colors = ['#e74c3c', '#3498db', '#27ae60']

for i in range(k_optimal):
    mask = clusters == i
    ax.scatter(X[:, 0][mask], X[:, 1][mask], c=colors[i], label=f'Klaster {i}', alpha=0.6, s=50)

# Centroidy
centroids = scaler.inverse_transform(kmeans.cluster_centers_)
ax.scatter(centroids[:, 0], centroids[:, 1], c='black', marker='X',
           s=200, edgecolors='white', linewidths=2, label='Centroidy')
ax.set_xlabel('Pierwsza cecha')
ax.set_ylabel('Druga cecha')
ax.set_title('Klasteryzacja danych syntetycznych – KMeans')
ax.legend()
ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

# ========================================
print(f"\nZadanie 6")
# ========================================

# Wczytanie danych
digits = load_digits()
X, y = digits.data, digits.target

# Standaryzacja
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# PCA do 2 komponentów
pca_2d = PCA(n_components=2)
X_pca = pca_2d.fit_transform(X_scaled)

print(f"\nPo PCA do 2D: {X_pca.shape}")
print(f"Wariancja wyjaśniona przez 2 komponenty: {pca_2d.explained_variance_ratio_.sum()*100:.1f}%")

# Wizualizacja 2D
fig, ax = plt.subplots(figsize=(12, 10))
scatter = ax.scatter(X_pca[:, 0], X_pca[:, 1], c=y, cmap='tab10', alpha=0.6, s=20)

ax.set_xlabel(f'PC1 ({pca_2d.explained_variance_ratio_[0]*100:.1f}% wariancji)')
ax.set_ylabel(f'PC2 ({pca_2d.explained_variance_ratio_[1]*100:.1f}% wariancji)')
ax.set_title('Digits dataset - PCA do 2D')

cbar = plt.colorbar(scatter, ax=ax)
cbar.set_label('Cyfra')
ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

# ========================================
print(f"\nZadanie 7")
# ========================================

# Wczytanie danych
iris = load_iris()
X, y = iris.data, iris.target

# Różne modele do porównania
model = RandomForestClassifier(n_estimators=100, random_state=42) # las losowy wykorzystujący wiele drzew decyzyjnych (100)

# 5-fold Stratified Cross-Validation
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
score = cross_val_score(model, X, y, cv=cv, scoring='accuracy')

print(f" Scores per fold: {score}")
print(f" Mean: {score.mean():.4f}")
print(f" Std: {score.std():.4f}")

# Wizualizacja
fig, ax = plt.subplots(figsize=(10, 6))

bp = ax.boxplot(score, widths=0.6, patch_artist=True)

colors = ['#3498db']

for patch, color in zip(bp['boxes'], colors):
    patch.set_facecolor(color)
    patch.set_alpha(0.7)

ax.set_xticks([1])
ax.set_xticklabels(['Random Forest'])
ax.set_ylabel('Accuracy')
ax.set_title('5-Fold Cross-Validation - Random Forest')
ax.grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.show()

# ========================================
print(f"\nZadanie 8")
# ========================================

# wczytanie danych
wine = load_wine()
X = wine.data
y = wine.target

# podział i preprocessing
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# standaryzacja
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# trening
model = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)

# Trening
model.fit(X_train_scaled, y_train)

# Predykcja
y_pred_train = model.predict(X_train_scaled)
y_pred_test = model.predict(X_test_scaled)

# Feature importance (dla Random Forest)
importance = (pd.DataFrame({'feature': wine.feature_names, 'importance': model.feature_importances_})
              .sort_values('importance', ascending=True))
print(importance)
fig, ax = plt.subplots(figsize=(10, 6))
ax.barh(importance['feature'], importance['importance'], color='steelblue') # poziomy wykres słupkowy
ax.bar_label(ax.containers[0], fmt='%.3f', padding=3)
ax.set_xlabel('Ważność cechy')
ax.set_title('Random Forest - Ważność cech')

plt.tight_layout()
plt.show()

# ========================================
print(f"\nZadanie 9")
# ========================================

# wczytanie danych
digits = load_digits()
X, y = digits.data, digits.target

# podziął danych
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# tworzę pipeline
pipeline_z_pca = Pipeline([
    ('scaler', StandardScaler()),
    ('pca', PCA(n_components=0.95)),
    ('model', LogisticRegression(max_iter=5000))
])

pipeline_bez_pca = Pipeline([
    ('scaler', StandardScaler()),
    ('model', LogisticRegression(max_iter=5000))
])


# walidacja krzyżowa (5-fold CV) na całym zbiorze X, y
scores_z_pca = cross_val_score(pipeline_z_pca, X, y, cv=5, scoring='accuracy')
scores_bez_pca = cross_val_score(pipeline_bez_pca, X, y, cv=5, scoring='accuracy')

for name, scores in [('Z PCA (95% wariancji)', scores_z_pca), ('Bez PCA (wszystkie 64 cechy)', scores_bez_pca)]:
    print(f"\n{name}:")
    print(f" Scores per fold: {scores.round(4)}")
    print(f" Mean: {scores.mean():.4f}")
    print(f" Std: {scores.std():.4f}")
    print(f" 95% CI: [{scores.mean() - 1.96 * scores.std():.4f}, "
          f"{scores.mean() + 1.96*scores.std():.4f}]")

# ========================================
print(f"\nZadanie 10")
# ========================================

data = load_breast_cancer()
X = data.data
y = data.target

# Podział i preprocessing
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Trening dwóch modeli
models = {
    'Logistic Regression': LogisticRegression(max_iter=1000, random_state=42),
    'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
    'SVM': SVC(probability=True, random_state=42)
}

results = {}

for name, model in models.items():
    # Trening
    model.fit(X_train_scaled, y_train)

    # Predykcje
    y_pred = model.predict(X_test_scaled)
    y_proba = model.predict_proba(X_test_scaled)[:, 1]

    # Metryki
    roc_auc = roc_auc_score(y_test, y_proba)
    cm = confusion_matrix(y_test, y_pred)
    results[name] = {
        'y_pred': y_pred,
        'y_proba': y_proba,
        'roc_auc': roc_auc,
        'cm': cm
    }

    print(f"\n{'='*40}")
    print(f"{name}")
    print(f"{'='*40}")
    print(f"ROC-AUC: {roc_auc:.4f}")
    print(f"\nConfusion Matrix:")
    print(f" Predicted")
    print(f" Malignant Benign")
    print(f"Actual Malignat {cm[0,0]:4d} {cm[0,1]:4d}")
    print(f" Benign {cm[1,0]:4d} {cm[1,1]:4d}")
    print(f"\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=data.target_names))

# Wizualizacja ROC Curves
fig, ax = plt.subplots(figsize=(10, 6))

for name, res in results.items():
    fpr, tpr, _ = roc_curve(y_test, res['y_proba'])
    ax.plot(fpr, tpr, label=f"{name} (AUC = {res['roc_auc']:.3f})", linewidth=2)

ax.plot([0, 1], [0, 1], 'k--', label='Random classifier')
ax.set_xlabel('False Positive Rate')
ax.set_ylabel('True Positive Rate')
ax.set_title('ROC Curves - Breast Cancer')
ax.legend()
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# ========================================
print(f"\nZadanie 11")
# ========================================

# wczytanie danych
iris = load_iris()
X = iris.data

# standaryzacja
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Metoda łokcia (Elbow method) - wybór liczby klastrów
inertias = []
silhouettes = []
K_range = range(2, 6)

for k in K_range:
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10) #
    kmeans.fit(X_scaled)
    inertias.append(kmeans.inertia_)
    silhouettes.append(silhouette_score(X_scaled, kmeans.labels_))

# Wizualizacja metody łokcia
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

axes[0].plot(K_range, inertias, 'bo-', linewidth=2, markersize=8)
axes[0].set_xlabel('Liczba klastrów (k)')
axes[0].set_ylabel('Inertia (within-cluster sum of squares)')
axes[0].set_title('Metoda łokcia (Elbow Method)')
axes[0].grid(True, alpha=0.3)

axes[1].plot(K_range, silhouettes, 'go-', linewidth=2, markersize=8)
axes[1].set_xlabel('Liczba klastrów (k)')
axes[1].set_ylabel('Silhouette Score')
axes[1].set_title('Silhouette Score vs liczba klastrów')
axes[1].grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

# dopasowanie modelu dla k=3
kmeans_3 = KMeans(n_clusters=3, random_state=42, n_init=10)
klastry = kmeans_3.fit_predict(X_scaled)

# 2. Porównanie prawdziwych gatunków ze znalezionymi klastrami
tabela = pd.crosstab(
    index=[iris.target_names[i] for i in iris.target],
    columns=klastry,
    rownames=['Prawdziwy gatunek'],
    colnames=['Znaleziony klaster']
)
print(tabela)

# ========================================
print(f"\nZadanie 12")
# ========================================

# 1. Wczytanie danych Digits
digits = load_digits()
X, y = digits.data, digits.target


# 2. Funkcja pomocnicza rysująca krzywą uczenia
def plot_learning_curve(estimator, title, X, y, ax, cv=5):
    train_sizes, train_scores, test_scores = learning_curve(
        estimator,
        X,
        y,
        cv=cv,
        n_jobs=-1,
        train_sizes=np.linspace(0.1, 1.0, 10),
        scoring='accuracy',
        random_state=42,
    )

    train_mean = train_scores.mean(axis=1)
    train_std = train_scores.std(axis=1)
    test_mean = test_scores.mean(axis=1)
    test_std = test_scores.std(axis=1)

    #Zakres niepewności (± odchylenie standardowe)
    ax.fill_between(
        train_sizes,
        train_mean - train_std,
        train_mean + train_std,
        alpha=0.2,
        color='blue',
    )

    ax.fill_between(
        train_sizes,
        test_mean - test_std,
        test_mean + test_std,
        alpha=0.2,
        color='orange',
    )

    # Główne linie wyników
    ax.plot(
        train_sizes,
        train_mean,
        'o-',
        color='blue',
        label='Training score',
        linewidth=2,
    )

    ax.plot(
        train_sizes,
        test_mean,
        'o-',
        color='orange',
        label='Cross-validation score',
        linewidth=2,
    )

    ax.set_xlabel('Rozmiar zbioru treningowego')
    ax.set_ylabel('Accuracy')
    ax.set_title(title)
    ax.legend(loc='lower right')
    ax.grid(True, alpha=0.3)
    ax.set_ylim(0.6, 1.03)

    # Różnica (luka) między wynikiem treningowym a walidacyjnym na końcu
    gap = train_mean[-1] - test_mean[-1]
    return gap


# 3. Porównanie 2 wymaganych modeli obok siebie
fig, axes = plt.subplots(1, 2, figsize=(13, 5))

models = [
    (
        DecisionTreeClassifier(max_depth=None, random_state=42),
        'Decision Tree (max_depth=None)\nPotencjalny overfitting',
    ),
    (
        RandomForestClassifier(n_estimators=50, max_depth=5, random_state=42),
        'Random Forest (n_estimators=50, max_depth=5)\nZbalansowany model',
    ),
]

for ax, (model, title) in zip(axes, models):
    gap = plot_learning_curve(model, title, X, y, ax)
    ax.annotate(
        f'Gap: {gap:.3f}',
        xy=(0.95, 0.25),
        xycoords='axes fraction',
        ha='right',
        fontsize=10,
        bbox=dict(boxstyle='round', facecolor='white', alpha=0.8),
    )

plt.suptitle(
    'Learning Curves - Porównanie Decision Tree vs Random Forest (Digits)',
    fontsize=14,
)

plt.tight_layout()
plt.show()