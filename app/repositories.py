# -------- IMPORT DB CLIENTS --------
from app.db.Postgres import get_pg_connection
from app.db.tidb import get_tidb_connection
from app.db.MongoDB import get_mongo
from app.db.redis import get_redis
from app.db.Neo4j import get_neo4j


# =====================================================
# CUSTOMERS (Postgres)
# =====================================================

def insert_customer(data):
    conn = get_pg_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO customers (id, name, email) VALUES (%s, %s, %s)",
        (data["id"], data["name"], data["email"])
    )

    conn.commit()
    cur.close()
    conn.close()


def fetch_customers():
    conn = get_pg_connection()
    cur = conn.cursor()

    cur.execute("SELECT id, name, email FROM customers")
    rows = cur.fetchall()

    cur.close()
    conn.close()

    return [{"id": r[0], "name": r[1], "email": r[2]} for r in rows]


# =====================================================
# MENU (TiDB)
# =====================================================

def insert_menu_item(data):
    conn = get_tidb_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO menu (id, name, price, available) VALUES (%s, %s, %s, %s)",
        (data["id"], data["name"], data["price"], data["available"])
    )

    conn.commit()
    cur.close()
    conn.close()


def fetch_menu_items():
    conn = get_tidb_connection()
    cur = conn.cursor()

    cur.execute("SELECT id, name, price, available FROM menu")
    rows = cur.fetchall()

    cur.close()
    conn.close()

    return [
        {"id": r[0], "name": r[1], "price": float(r[2]), "available": bool(r[3])}
        for r in rows
    ]


# =====================================================
# ORDERS (MongoDB)
# =====================================================

def insert_order(data):
    db = get_mongo()["schooldb"]

    result = db.orders.insert_one(data)

    # 👇 convert ObjectId to string
    data["_id"] = str(result.inserted_id)

    return data

def fetch_orders():
    db = get_mongo()["schooldb"]

    result = []
    for o in db.orders.find():
        result.append({
            "id": o.get("id"),
            "customer_id": o.get("customer_id"),
            "items": o.get("items"),
            "total_price": o.get("total_price"),
            "_id": str(o.get("_id"))  # 👈 IMPORTANT
        })

    return result


# =====================================================
# REDIS (Delivery)
# =====================================================

def set_delivery(order_id, status):
    r = get_redis()
    r.set(f"delivery:{order_id}", status)


def get_delivery(order_id):
    r = get_redis()
    return r.get(f"delivery:{order_id}")


# =====================================================
# NEO4J (Order Status)
# =====================================================

def insert_order_status(order_id, status):
    driver = get_neo4j()

    with driver.session() as session:
        session.run(
            """
            MERGE (o:Order {id: $order_id})
            MERGE (s:Status {name: $status})
            MERGE (o)-[:HAS_STATUS]->(s)
            """,
            order_id=order_id,
            status=status
        )


def fetch_order_status(order_id):
    driver = get_neo4j()

    with driver.session() as session:
        result = session.run(
            """
            MATCH (o:Order {id: $order_id})-[:HAS_STATUS]->(s:Status)
            RETURN s.name AS status
            """,
            order_id=order_id
        )

        return [r["status"] for r in result]