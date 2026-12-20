
import pandas as pd
from veritabani import engine

try:
    # CSV dosyasını oku
    veri = pd.read_csv("Mall_Customers.csv")

    print("Veri seti başarıyla okundu.")
    print("Veri setinin boyutu:", veri.shape)
    print(veri.head())

    # Verileri PostgreSQL'e aktar
    veri.to_sql(
        "musteriler",
        engine,
        if_exists="replace",
        index=False
    )

    print("Müşteri verileri PostgreSQL'e başarıyla aktarıldı!")

except Exception as hata:
    print("Veri aktarım hatası:", hata)
