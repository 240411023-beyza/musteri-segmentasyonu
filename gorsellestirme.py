
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from veritabani import engine

# Segment bilgilerini PostgreSQL'den çek
veri = pd.read_sql("SELECT * FROM musteriler", engine)

# Grafik görünümü
sns.set_theme(style="whitegrid")

# 1. Segmentlerdeki müşteri sayıları
plt.figure(figsize=(8, 5))
sns.countplot(data=veri, x="Segment")
plt.title("Segmentlere Göre Müşteri Sayısı")
plt.xlabel("Müşteri Segmenti")
plt.ylabel("Müşteri Sayısı")
plt.savefig("segment_musteri_sayilari.png")
plt.show()

# 2. Gelir ve harcama puanına göre müşteri dağılımı
plt.figure(figsize=(9, 6))
sns.scatterplot(
    data=veri,
    x="Annual Income (k$)",
    y="Spending Score (1-100)",
    hue="Segment",
    palette="deep",
    s=80
)
plt.title("Müşteri Segmentasyonu - K-Means")
plt.xlabel("Yıllık Gelir (k$)")
plt.ylabel("Harcama Puanı")
plt.savefig("musteri_segmentleri.png")
plt.show()

print("Grafikler başarıyla oluşturuldu!")
