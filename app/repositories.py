from __future__ import annotations

from uuid import uuid4, UUID
from typing import Any

from app.db.Postgres import connect as pg_connect
from app.db.MongoDB import connect as mongo_connect
from app.db.Neo4j import connect as neo4j_connect
from app.db.redis import connect as redis_connect
from app.db.tidb import connect as tidb_connect


# -----------------------
# Postgres: Students
# -----------------------
def pg_init() -> None:
    """Create table if not exists (beginner-friendly, no migrations)."""
    conn = pg_connect()
    with conn.cursor() as cur:
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS students (
                id UUID PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE
            );
            """
        )
    conn.commit()


def create_student(name: str, email: str) -> dict[str, Any]:
    conn = pg_connect()
    student_id = uuid4()
    with conn.cursor() as cur:
        cur.execute(
            "INSERT INTO students (id, name, email) VALUES (%s, %s, %s) RETURNING id, name, email;",
            (str(student_id), name, email),
        )
        row = cur.fetchone()
    conn.commit()
    return {"id": UUID(row[0]), "name": row[1], "email": row[2]}


def list_students() -> list[dict[str, Any]]:
    conn = pg_connect()
    with conn.cursor() as cur:
        cur.execute("SELECT id, name, email FROM students ORDER BY name ASC;")
        rows = cur.fetchall()
    return [{"id": UUID(r[0]), "name": r[1], "email": r[2]} for r in rows]


def get_student(student_id: UUID) -> dict[str, Any] | None:
    conn = pg_connect()
    with conn.cursor() as cur:
        cur.execute("SELECT id, name, email FROM students WHERE id=%s;", (str(student_id),))
        row = cur.fetchone()
    if not row:
        return None
    return {"id": UUID(row[0]), "name": row[1], "email": row[2]}


def delete_student(student_id: UUID) -> bool:
    conn = pg_connect()
    with conn.cursor() as cur:
        cur.execute("DELETE FROM students WHERE id=%s;", (str(student_id),))
        deleted = cur.rowcount
    conn.commit()
    return deleted > 0


# -----------------------
# MongoDB: Items
# -----------------------
def create_item(title: str, description: str | None, location_found: str) -> dict[str, Any]:
    db = mongo_connect()
    item_id = uuid4()
    db["items"].insert_one(
        {
            "_id": str(item_id),
            "title": title,
            "description": description,
            "location_found": location_found,
        }
    )
    return {
        "id": UUID(str(item_id)),
        "title": title,
        "description": description,
        "location_found": location_found,
    }


def list_items() -> list[dict[str, Any]]:
    db = mongo_connect()
    docs = db["items"].find().limit(200)
    out: list[dict[str, Any]] = []
    for d in docs:
        out.append(
            {
                "id": UUID(d["_id"]),
                "title": d.get("title", ""),
                "description": d.get("description"),
                "location_found": d.get("location_found", ""),
            }
        )
    return out


def get_item(item_id: UUID) -> dict[str, Any] | None:
    db = mongo_connect()
    d = db["items"].find_one({"_id": str(item_id)})
    if not d:
        return None
    return {
        "id": UUID(d["_id"]),
        "title": d.get("title", ""),
        "description": d.get("description"),
        "location_found": d.get("location_found", ""),
    }


# -----------------------
# Neo4j: Claims
# -----------------------
def create_claim(student_id: UUID, item_id: UUID) -> None:
    driver = neo4j_connect()
    with driver.session() as session:
        session.run(
            """
            MERGE (s:Student {id: $sid})
            MERGE (i:Item {id: $iid})
            MERGE (s)-[:CLAIMED]->(i)
            """,
            sid=str(student_id),
            iid=str(item_id),
        )


def list_claimers(item_id: UUID) -> list[str]:
    """Return list of student IDs (as strings) who claimed an item."""
    driver = neo4j_connect()
    with driver.session() as session:
        result = session.run(
            """
            MATCH (s:Student)-[:CLAIMED]->(i:Item {id: $iid})
            RETURN s.id AS student_id
            """,
            iid=str(item_id),
        )
        return [r["student_id"] for r in result]


# -----------------------
# Redis: Likes (Upvotes)
# -----------------------
def like_item(item_id: UUID) -> int:
    r = redis_connect()
    key = f"likes:item:{item_id}"
    return int(r.incr(key))


def get_item_likes(item_id: UUID) -> int:
    r = redis_connect()
    key = f"likes:item:{item_id}"
    val = r.get(key)
    return int(val) if val else 0


# -----------------------
# TiDB: Notifications
# -----------------------
def tidb_init() -> None:
    conn = tidb_connect()
    with conn.cursor() as cur:
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS notifications (
                id CHAR(36) PRIMARY KEY,
                message VARCHAR(300) NOT NULL
            );
            """
        )
    conn.commit()


def create_notification(message: str) -> dict[str, Any]:
    conn = tidb_connect()
    notif_id = uuid4()
    with conn.cursor() as cur:
        cur.execute(
            "INSERT INTO notifications (id, message) VALUES (%s, %s);",
            (str(notif_id), message),
        )
    conn.commit()
    return {"id": UUID(str(notif_id)), "message": message}


def list_notifications() -> list[dict[str, Any]]:
    conn = tidb_connect()
    with conn.cursor() as cur:
        cur.execute("SELECT id, message FROM notifications ORDER BY id DESC LIMIT 200;")
        rows = cur.fetchall()
    return [{"id": UUID(r[0]), "message": r[1]} for r in rows]