
import os
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

DB_USER = "postgres"
DB_PASSWORD = "Odev2026!"
DB_HOST = os.getenv("DB_HOST") or "host.docker.internal"
DB_PORT = "5432"
DB_NAME = "odev_db"

DATABASE_URL = URL.create(
    drivername="postgresql+psycopg2",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=int(DB_PORT),
    database=DB_NAME
)

engine = create_engine(DATABASE_URL)


def baglantiyi_kontrol_et():
    try:
        with engine.connect() as connection:
            sonuc = connection.execute(text("SELECT version()"))
            print("PostgreSQL bağlantısı başarılı!")
            print(sonuc.fetchone()[0])

    except Exception as hata:
        print("Bağlantı hatası:", hata)


if __name__ == "__main__":
    baglantiyi_kontrol_et()
