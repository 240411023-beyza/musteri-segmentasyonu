
import pandas as pd
from sklearn.preprocessing import StandardScaler
from veritabani import engine

# Verileri doğrudan PostgreSQL'den çek
veri = pd.read_sql("SELECT * FROM musteriler", engine)

print("Eksik değer sayıları:")
print(veri.isnull().sum())

print("\nTekrarlanan kayıt sayısı:")
print(veri.duplicated().sum())

# Modelde kullanacağımız değişkenleri seç
model_verisi = veri[["Annual Income (k$)", "Spending Score (1-100)"]].copy()

# Ölçeklendirme
olcekleyici = StandardScaler()
olcekli_veri = olcekleyici.fit_transform(model_verisi)

print("\nVeri ön işleme tamamlandı!")
print("Ölçeklendirilmiş veri boyutu:", olcekli_veri.shape)
print("İlk 5 kayıt:")
print(olcekli_veri[:5])
