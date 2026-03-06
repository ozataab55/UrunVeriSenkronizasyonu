"""
Mock API module: simulates an external product API using in-memory data.
In a real scenario this would be replaced by HTTP calls to an e-commerce API.
"""

MOCK_API_PRODUCTS = [
    {"sku": "SKU-001", "name": "Wireless Mouse", "price": 27.99, "stock": 140},
    {"sku": "SKU-002", "name": "USB-C Hub", "price": 45.50, "stock": 80},
    {"sku": "SKU-003", "name": "Mechanical Keyboard", "price": 89.00, "stock": 30},
    {"sku": "SKU-004", "name": "Monitor Stand", "price": 34.99, "stock": 120},
    {"sku": "SKU-005", "name": "Webcam HD 1080p", "price": 54.99, "stock": 60},
    {"sku": "SKU-006", "name": "Laptop Stand Aluminum", "price": 42.00, "stock": 25},
]


def fetch_products_from_api() -> list:
    """
    Simulate fetching product list from an external API.
    Returns a list of product dicts with keys: sku, name, price, stock.
    """
    return [dict(p) for p in MOCK_API_PRODUCTS]
