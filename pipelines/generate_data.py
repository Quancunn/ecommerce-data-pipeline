from __future__ import annotations
import random
from datetime import datetime, timedelta, timezone
from dataclasses import dataclass
from faker import Faker

fake = Faker()

PAYMENTS = ["CARD", "COD", "EWALLET", "BANK_TRANSFER"]
STATUSES = ["PAID", "SHIPPED", "COMPLETED", "CANCELLED"]
CATEGORIES = ["Laundry", "Home", "Beauty", "Grocery", "Pet", "Electronics"]

@dataclass
class Batch:
    customers: list[dict]
    products: list[dict]
    orders: list[dict]
    order_items: list[dict]

def _utcnow():
    return datetime.now(timezone.utc)

def generate_batch(
    seed: int = 42,
    n_customers: int = 80,
    n_products: int = 40,
    n_orders: int = 200,
    start_days_ago: int = 14
) -> Batch:
    random.seed(seed)
    Faker.seed(seed)

    now = _utcnow()
    start = now - timedelta(days=start_days_ago)

    # Deterministic IDs so you can run multiple times without collisions by changing seed
    customers = []
    for i in range(1, n_customers + 1):
        customers.append({
            "customer_id": i,
            "full_name": fake.name(),
            "email": f"user{i}@example.com",
            "city": fake.city(),
            "created_at": start + timedelta(days=random.randint(0, start_days_ago))
        })

    products = []
    for i in range(1, n_products + 1):
        price = round(random.uniform(1.5, 40.0), 2)
        products.append({
            "product_id": i,
            "product_name": f"{fake.word().title()} {fake.word().title()}",
            "category": random.choice(CATEGORIES),
            "unit_price": price,
            "active": True
        })

    orders = []
    order_items = []
    order_item_id = 1
    for oid in range(1, n_orders + 1):
        customer_id = random.randint(1, n_customers)
        order_ts = start + timedelta(minutes=random.randint(0, start_days_ago * 24 * 60))
        status = random.choices(STATUSES, weights=[55, 20, 15, 10])[0]
        pm = random.choice(PAYMENTS)
        orders.append({
            "order_id": oid,
            "customer_id": customer_id,
            "order_ts": order_ts,
            "status": status,
            "payment_method": pm
        })

        # 1..4 items each order
        for _ in range(random.randint(1, 4)):
            pid = random.randint(1, n_products)
            qty = random.randint(1, 4)
            unit_price = next(p["unit_price"] for p in products if p["product_id"] == pid)
            order_items.append({
                "order_item_id": order_item_id,
                "order_id": oid,
                "product_id": pid,
                "quantity": qty,
                "unit_price": unit_price
            })
            order_item_id += 1

    return Batch(customers, products, orders, order_items)
