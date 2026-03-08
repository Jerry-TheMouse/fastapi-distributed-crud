import os
import psycopg2
from psycopg2.extensions import connection as PgConnection


_conn: PgConnection | None = None


def connect() -> PgConnection:
    """Connect to Neon Postgres and return a singleton connection."""
    global _conn
    if _conn is not None:
        return _conn

    url = os.getenv("POSTGRES_URL")
    if not url:
        raise ValueError("POSTGRES_URL is missing")

    _conn = psycopg2.connect(url)
    return _conn


def ping() -> bool:
    """Return True if Postgres connection works."""
    conn = connect()
    with conn.cursor() as cur:
        cur.execute("SELECT 1;")
        row = cur.fetchone()
    return row is not None and row[0] == 1


def close() -> None:
    """Close the Postgres connection if open."""
    global _conn
    if _conn is not None:
        _conn.close()
        _conn = None