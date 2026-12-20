
import pandas as pd
from sqlalchemy import text
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from veritabani import engine

veri = pd.read_sql("SELECT * FROM musteriler", engine)

X = veri[["Annual Income (k$)", "Spending Score (1-100)"]]

olcekleyici = StandardScaler()
X_scaled = olcekleyici.fit_transform(X)

model = KMeans(n_clusters=5, random_state=42, n_init=10)
veri["Segment"] = model.fit_predict(X_scaled)

with engine.begin() as connection:
    connection.execute(text("""
        ALTER TABLE musteriler
        ADD COLUMN IF NOT EXISTS "Segment" INTEGER
    """))

    for _, satir in veri.iterrows():
        connection.execute(
            text("""
                UPDATE musteriler
                SET "Segment" = :segment
                WHERE "CustomerID" = :customer_id
            """),
            {
                "segment": int(satir["Segment"]),
                "customer_id": int(satir["CustomerID"])
            }
        )

print("200 müşterinin segment bilgileri güncellendi!")
print(veri[["CustomerID", "Segment"]].head())


