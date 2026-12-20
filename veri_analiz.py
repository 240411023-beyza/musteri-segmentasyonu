
import pandas as pd
from veritabani import engine

try:
    sorgu = "SELECT * FROM musteriler"

    veri = pd.read_sql(sorgu, engine)

    print("Veriler PostgreSQL'den başarıyla çekildi!")
    print("Toplam müşteri sayısı:", len(veri))

    print("\nİlk 5 müşteri:")
    print(veri.head())

    print("\nVeri setinin bilgileri:")
    print(veri.info())

except Exception as hata:
    print("Veri çekme hatası:", hata)
