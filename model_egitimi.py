
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score
from veritabani import engine

# Verileri PostgreSQL'den çek
veri = pd.read_sql("SELECT * FROM musteriler", engine)

# Model değişkenlerini seç
X = veri[["Annual Income (k$)", "Spending Score (1-100)"]]

# Ölçeklendirme
olcekleyici = StandardScaler()
X_scaled = olcekleyici.fit_transform(X)

# K-Means modelini eğit
model = KMeans(n_clusters=5, random_state=42, n_init=10)
veri["Segment"] = model.fit_predict(X_scaled)

# Model değerlendirmesi
skor = silhouette_score(X_scaled, veri["Segment"])

print("K-Means modeli başarıyla eğitildi!")
print("Oluşturulan segment sayısı:", veri["Segment"].nunique())
print("Silhouette Score:", round(skor, 3))

print("\nSegment başına müşteri sayısı:")
print(veri["Segment"].value_counts().sort_index())
