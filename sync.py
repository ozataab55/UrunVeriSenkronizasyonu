import csv
import os
from typing import List

from db import (
    get_connection,
    ensure_database_and_table,
    insert_product,
    get_product_by_sku,
)
from api_mock import fetch_products_from_api


def load_csv_products(csv_path: str) -> List[dict]:
    products = []
    path = os.path.join(os.path.dirname(__file__), csv_path) if not os.path.isabs(csv_path) else csv_path
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            products.append({
                "sku": row["sku"].strip(),
                "name": row["name"].strip(),
                "price": float(row["price"].strip()),
                "stock": int(row["stock"].strip()),
            })
    return products


def load_initial_from_csv(csv_path: str) -> int:
    conn = get_connection(include_database=False)
    try:
        ensure_database_and_table(conn)
        products = load_csv_products(csv_path)
        for p in products:
            insert_product(conn, p["sku"], p["name"], p["price"], p["stock"])
        return len(products)
    finally:
        conn.close()


def sync_with_api() -> dict:
    report = {"updated": 0, "inserted": 0, "unchanged": 0}
    api_products = fetch_products_from_api()
    conn = get_connection()
    try:
        for p in api_products:
            sku, name, price, stock = p["sku"], p["name"], float(p["price"]), int(p["stock"])
            existing = get_product_by_sku(conn, sku)
            if existing is None:
                insert_product(conn, sku, name, price, stock)
                report["inserted"] += 1
            else:
                if existing["price"] != price or existing["stock"] != stock:
                    insert_product(conn, sku, name, price, stock)
                    report["updated"] += 1
                else:
                    report["unchanged"] += 1
        return report
    finally:
        conn.close()


def print_sync_report(initial_count: int, sync_report: dict) -> None:
    print("\n" + "=" * 50)
    print("  ÜRÜN SENKRON RAPORU")
    print("=" * 50)
    print(f"  CSV'den ilk yükleme     : {initial_count} ürün")
    print(f"  API senkronu sonrası    :")
    print(f"    - Güncellenen (fiyat/stok değişen) : {sync_report['updated']}")
    print(f"    - Eklenen (API'den yeni gelen)     : {sync_report['inserted']}")
    print(f"    - Değişmeyen                      : {sync_report['unchanged']}")
    print("=" * 50 + "\n")
