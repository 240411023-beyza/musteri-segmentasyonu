
import pandas as pd
from veritabani import engine

# Segment bilgilerini PostgreSQL'den çek
veri = pd.read_sql("SELECT * FROM musteriler", engine)

# Her segmentin özelliklerini hesapla
analiz = veri.groupby("Segment").agg(
    Musteri_Sayisi=("CustomerID", "count"),
    Ortalama_Yas=("Age", "mean"),
    Ortalama_Gelir=("Annual Income (k$)", "mean"),
    Ortalama_Harcama=("Spending Score (1-100)", "mean")
).round(2)

print("MÜŞTERİ SEGMENT ANALİZİ")
print(analiz)

# Analiz sonuçlarını CSV olarak kaydet
analiz.to_csv("segment_analiz_sonuclari.csv")

print("\nSegment analizi başarıyla tamamlandı!")
