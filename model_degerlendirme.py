
import pandas as pd
from sqlalchemy import text
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score, davies_bouldin_score

from veritabani import engine

print("MODEL DEGERLENDIRME BASLADI")

# 1. Verileri dogrudan PostgreSQL veritabanindan cek
sorgu = """
SELECT "Annual Income (k$)", "Spending Score (1-100)"
FROM musteriler
"""

with engine.connect() as connection:
    veri = pd.read_sql(text(sorgu), connection)

# 2. Ozellikleri belirle
X = veri[["Annual Income (k$)", "Spending Score (1-100)"]]

# 3. Egitim ve test verilerini ayir
X_egitim, X_test = train_test_split(
    X, test_size=0.20, random_state=42
)

print("Egitim veri sayisi:", len(X_egitim))
print("Test veri sayisi:", len(X_test))

# 4. Verileri olceklendir
olceklendirici = StandardScaler()

X_egitim_scaled = olceklendirici.fit_transform(X_egitim)
X_test_scaled = olceklendirici.transform(X_test)

# 5. K-Means modelini egit
model = KMeans(n_clusters=5, random_state=42, n_init=10)
model.fit(X_egitim_scaled)

# 6. Test verisi icin kume tahminleri yap
test_tahminleri = model.predict(X_test_scaled)

# 7. Model performansini degerlendir
silhouette = silhouette_score(X_test_scaled, test_tahminleri)
davies_bouldin = davies_bouldin_score(X_test_scaled, test_tahminleri)

print("\nMODEL PERFORMANS SONUCLARI")
print("--------------------------------")
print("Silhouette Score:", round(silhouette, 4))
print("Davies-Bouldin Score:", round(davies_bouldin, 4))
print("Modeldeki kume sayisi:", 5)
print("\nModel degerlendirmesi basariyla tamamlandi!")
