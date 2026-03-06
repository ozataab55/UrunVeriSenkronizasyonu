-- Ürün Veri Senkronizasyonu

Bu proje, ürün verilerini CSV dosyasından okuyup MySQL veritabanına aktaran ve sahte API verisiyle karşılaştırarak güncelleyen basit bir Python otomasyon çalışmasıdır.

-- Kullanılanlar

- Python
- MySQL
- pymysql

-- Dosyalar

- `main.py` → uygulamayı çalıştırır
- `db.py` → veritabanı işlemleri
- `sync.py` → senkronizasyon mantığı
- `api_mock.py` → örnek API verisi
- `products.csv` → ürün listesi

-- Ne yapıyor?

- CSV dosyasındaki ürünleri okur
- MySQL’de tabloyu oluşturur
- Ürünleri veritabanına ekler
- API’den gelen verilerle karşılaştırır
- Fiyat veya stok değiştiyse günceller
- Yeni ürün varsa ekler

-- Çalıştırma

Önce gerekli paketi yükleyin:

```bash
pip install -r requirements.txt