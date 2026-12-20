
import streamlit as st
import pandas as pd
from sqlalchemy import text
from veritabani import engine

st.set_page_config(
    page_title="Müşteri Segmentasyonu",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Müşteri Segmentasyonu Yönetim Paneli")
st.write("PostgreSQL ve K-Means ile müşteri analizleri")

@st.cache_data(ttl=30)
def verileri_getir():
    with engine.connect() as connection:
        return pd.read_sql(
            text("SELECT * FROM musteriler"),
            connection
        )

try:
    df = verileri_getir()

    st.success("PostgreSQL veritabanı bağlantısı başarılı!")

    # Genel bakış
    st.header("Genel Bakış")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Toplam Müşteri", len(df))
    c2.metric("Segment Sayısı", df["Segment"].nunique())
    c3.metric("Ortalama Yaş", f"{df['Age'].mean():.1f}")
    c4.metric("Ortalama Harcama", f"{df['Spending Score (1-100)'].mean():.1f}")

    st.divider()

    # Müşteri kayıtları
    st.header("👥 Müşteri Kayıtları")
    st.dataframe(df, use_container_width=True)

    # Segment dağılımı
    st.header("📊 Segment Dağılımı")

    dagilim = (
        df["Segment"]
        .value_counts()
        .sort_index()
        .rename_axis("Segment")
        .rename("Müşteri Sayısı")
    )

    sol, sag = st.columns(2)

    with sol:
        st.subheader("Segmentlere Göre Müşteri Sayısı")
        st.bar_chart(dagilim)

    with sag:
        st.subheader("Segment Dağılım Tablosu")
        st.dataframe(dagilim, use_container_width=True)

    # Segment analizleri
    st.divider()
    st.header("🔍 Segment Analizleri")

    analiz = df.groupby("Segment").agg(
        Musteri_Sayisi=("CustomerID", "count"),
        Ortalama_Yas=("Age", "mean"),
        Ortalama_Gelir=("Annual Income (k$)", "mean"),
        Ortalama_Harcama=("Spending Score (1-100)", "mean")
    ).round(2)

    st.subheader("Segmentlerin Karşılaştırılması")
    st.dataframe(analiz, use_container_width=True)

    st.subheader("Segmentlere Göre Ortalama Gelir")
    st.bar_chart(analiz["Ortalama_Gelir"])

    st.subheader("Segmentlere Göre Ortalama Harcama")
    st.bar_chart(analiz["Ortalama_Harcama"])

    # Gelir ve harcama ilişkisi
    st.divider()
    st.header("💡 Gelir ve Harcama Analizi")

    st.scatter_chart(
        df,
        x="Annual Income (k$)",
        y="Spending Score (1-100)",
        color="Segment"
    )

    # Model değerlendirme
    st.divider()
    st.header("🤖 K-Means Model Değerlendirmesi")

    m1, m2 = st.columns(2)

    m1.metric("Silhouette Score", "0.5627")
    m2.metric("Davies-Bouldin Score", "0.5355")

    st.info(
        "Model 5 müşteri segmenti oluşturmuştur. "
        "Silhouette Score ve Davies-Bouldin Score "
        "modelin kümeleme performansını değerlendirmek için kullanılmıştır."
    )

    st.divider()
    st.caption(
        "Müşteri Segmentasyonu Projesi | "
        "Python + PostgreSQL + K-Means"
    )

except Exception as hata:
    st.error("Veriler analiz edilirken hata oluştu.")
    st.code(str(hata))

