# Müşteri Segmentasyonu Projesi

## Proje Hakkında

Bu proje, müşterilerin yaş, yıllık gelir ve harcama puanı gibi özelliklerinden yararlanarak benzer alışveriş davranışlarına sahip müşteri gruplarını belirlemek amacıyla geliştirilmiştir.

Proje kapsamında Python, PostgreSQL ve K-Means kümeleme algoritması kullanılmıştır.

## Projenin Amacı

Müşterileri alışveriş davranışlarına göre anlamlı segmentlere ayırmak, müşteri profillerini analiz etmek ve işletmelerin pazarlama stratejilerine katkı sağlayabilecek sonuçlar elde etmektir.

## Kullanılan Teknolojiler

- Python
- PostgreSQL
- Docker
- Streamlit
- Pandas ve NumPy
- Scikit-learn
- Matplotlib ve Seaborn
- SQLAlchemy

## Veri Seti

Projede Mall Customers veri seti kullanılmıştır. Veri seti 200 müşteriye ait bilgileri içermektedir.

Analizlerde özellikle şu değişkenlerden yararlanılmıştır:

- CustomerID
- Gender
- Age
- Annual Income (k$)
- Spending Score (1-100)

## Makine Öğrenmesi

Müşteri segmentasyonu için K-Means kümeleme algoritması kullanılmıştır.

- Özellikler: Annual Income ve Spending Score
- Veri ölçeklendirme: StandardScaler
- Küme sayısı: 5

## Model Değerlendirme

Model performansını değerlendirmek için aşağıdaki metrikler kullanılmıştır:

- Silhouette Score: 0.5627
- Davies-Bouldin Score: 0.5355

## Proje Özellikleri

- CSV verilerinin PostgreSQL veritabanına aktarılması
- Verilerin analiz ve ön işleme aşamalarından geçirilmesi
- K-Means ile müşteri segmentlerinin oluşturulması
- Segment sonuçlarının veritabanına kaydedilmesi
- Grafiklerle verilerin görselleştirilmesi
- Streamlit ile etkileşimli kullanıcı arayüzü

## Projeyi Çalıştırma

Öncelikle Docker ve PostgreSQL servislerinin çalışır durumda olması gerekir.

Uygulamayı Docker Compose ile başlatmak için:

```bash
docker compose up -d --build
```

Ardından tarayıcıdan aşağıdaki adres açılır:

```text
http://localhost:8501
```

## Geliştirici

**Beyza Aydın**

Biruni Üniversitesi – Yazılım Mühendisliği

Öğrenci Numarası: 240411023

## Lisans

Bu proje eğitim ve akademik çalışma amacıyla geliştirilmiştir.