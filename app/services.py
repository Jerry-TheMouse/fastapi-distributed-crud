import uuid

# -------- IMPORT REPOSITORIES --------
from app.repositories import (
    insert_customer,
    fetch_customers,
    insert_menu_item,
    fetch_menu_items,
    insert_order,
    fetch_orders,
    set_delivery,
    get_delivery,
    insert_order_status,
    fetch_order_status,
)

from app.db.Postgres import get_pg_connection
from app.db.tidb import get_tidb_connection


# =====================================================
# INIT TABLES
# =====================================================

def init_tables():
    """
    Create SQL tables if they don't exist.
    """

    # Postgres - customers
    conn = get_pg_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            id TEXT PRIMARY KEY,
            name TEXT,
            email TEXT
        );
    """)
    conn.commit()
    cur.close()
    conn.close()

    # TiDB - menu
    conn = get_tidb_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS menu (
        id VARCHAR(36) PRIMARY KEY,
        name VARCHAR(255),
        price FLOAT,
        available BOOLEAN
    );
    """)
    conn.commit()
    cur.close()
    conn.close()


# =====================================================
# CUSTOMERS
# =====================================================

def create_customer(data):
    customer = data.dict()
    customer["id"] = str(uuid.uuid4())

    insert_customer(customer)
    return customer


def get_customers():
    return fetch_customers()


# =====================================================
# MENU
# =====================================================

def create_menu_item(data):
    item = data.dict()
    item["id"] = str(uuid.uuid4())

    insert_menu_item(item)
    return item


def get_menu_items():
    return fetch_menu_items()


# =====================================================
# ORDERS
# =====================================================

def create_order(data):
    order = data.dict()
    order["id"] = str(uuid.uuid4())

    saved = insert_order(order)
    return saved


def get_orders():
    return fetch_orders()


# =====================================================
# DELIVERY (Redis)
# =====================================================

def set_delivery_status(order_id, status):
    set_delivery(order_id, status)
    return {"order_id": order_id, "status": status}


def get_delivery_status(order_id):
    return {"order_id": order_id, "status": get_delivery(order_id)}


# =====================================================
# ORDER STATUS (Neo4j)
# =====================================================

def create_order_status(data):
    insert_order_status(data.order_id, data.status)
    return data


def get_order_status(order_id):
    return fetch_order_status(order_id)