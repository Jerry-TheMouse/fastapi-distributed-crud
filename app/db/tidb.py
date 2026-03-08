import os
import pymysql
from pymysql.connections import Connection


_conn: Connection | None = None


def connect() -> Connection:
    """Connect to TiDB (MySQL-compatible). Uses TLS CA cert if provided."""
    global _conn
    if _conn is not None:
        return _conn

    url = os.getenv("TIDB_URL")
    if not url:
        raise ValueError("TIDB_URL is missing")

    # We keep parsing simple (beginner-friendly): use pymysql's connect args instead of fancy parsing.
    # Expected URL format:
    # mysql+pymysql://user:pass@host:4000/dbname
    # We'll parse manually using urllib.
    from urllib.parse import urlparse

    parsed = urlparse(url.replace("mysql+pymysql://", "mysql://"))
    host = parsed.hostname
    port = parsed.port or 4000
    user = parsed.username
    password = parsed.password
    dbname = parsed.path.lstrip("/") if parsed.path else ""

    if not host or not user or not password or not dbname:
        raise ValueError("TIDB_URL is invalid (missing host/user/password/dbname)")

    # Optional: TLS CA cert path (we will use this later)
    ca_path = os.getenv("TIDB_CA_PATH", "").strip()

    ssl_kwargs = None
    if ca_path:
        ssl_kwargs = {"ca": ca_path}

    _conn = pymysql.connect(
        host=host,
        port=port,
        user=user,
        password=password,
        database=dbname,
        ssl=ssl_kwargs,
    )
    return _conn


def ping() -> bool:
    """Return True if TiDB connection works."""
    conn = connect()
    with conn.cursor() as cur:
        cur.execute("SELECT 1;")
        row = cur.fetchone()
    return row is not None and row[0] == 1


def close() -> None:
    """Close TiDB connection if open."""
    global _conn
    if _conn is not None:
        _conn.close()
        _conn = None