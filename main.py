from sync import load_initial_from_csv, sync_with_api, print_sync_report

CSV_FILE = "products.csv"


def main() -> None:
    print("Ürün Veri Senkronu - Başlatılıyor...")
    print("Adım 1: CSV dosyasından ürünler MySQL'e yükleniyor...")
    initial_count = load_initial_from_csv(CSV_FILE)
    print(f"{CSV_FILE} dosyasından {initial_count} ürün yüklendi.")

    print("\nAdım 2: API verisi ile senkronize ediliyor (sahte API)...")
    sync_report = sync_with_api()

    print_sync_report(initial_count, sync_report)
    print("Senkronizasyon başarıyla tamamlandı.")


if __name__ == "__main__":
    main()
