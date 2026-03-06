import pymysql
from datetime import datetime
from typing import List, Optional

DEFAULT_CONFIG = {
    "host": "localhost",
    "port": 3306,
    "user": "root",
    "password": "",
    "database": "product_sync_db",
    "charset": "utf8mb4",
    "cursorclass": pymysql.cursors.DictCursor,
}


def get_connection(include_database: bool = True) -> pymysql.Connection:
    config = DEFAULT_CONFIG.copy()
    if not include_database:
        config.pop("database", None)
    return pymysql.connect(**config)


def ensure_database_and_table(conn: pymysql.Connection) -> None:
    db_name = DEFAULT_CONFIG["database"]
    with conn.cursor() as cur:
        cur.execute(f"CREATE DATABASE IF NOT EXISTS `{db_name}` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
        conn.commit()
    conn.select_db(db_name)

    create_table_sql = """
    CREATE TABLE IF NOT EXISTS products (
        sku VARCHAR(50) PRIMARY KEY,
        name VARCHAR(255) NOT NULL,
        price DECIMAL(10,2) NOT NULL,
        stock INT NOT NULL,
        last_updated DATETIME NOT NULL
    )
    """
    with conn.cursor() as cur:
        cur.execute(create_table_sql)
        conn.commit()


def insert_product(
    conn: pymysql.Connection,
    sku: str,
    name: str,
    price: float,
    stock: int,
) -> None:
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    sql = """
    INSERT INTO products (sku, name, price, stock, last_updated)
    VALUES (%s, %s, %s, %s, %s)
    ON DUPLICATE KEY UPDATE
        name = VALUES(name),
        price = VALUES(price),
        stock = VALUES(stock),
        last_updated = VALUES(last_updated)
    """
    with conn.cursor() as cur:
        cur.execute(sql, (sku, name, price, stock, now))
        conn.commit()


def get_product_by_sku(conn: pymysql.Connection, sku: str) -> Optional[dict]:
    sql = "SELECT sku, name, price, stock, last_updated FROM products WHERE sku = %s"
    with conn.cursor() as cur:
        cur.execute(sql, (sku,))
        return cur.fetchone()


def get_all_products(conn: pymysql.Connection) -> List[dict]:
    sql = "SELECT sku, name, price, stock, last_updated FROM products"
    with conn.cursor() as cur:
        cur.execute(sql)
        return cur.fetchall()
