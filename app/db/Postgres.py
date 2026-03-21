import psycopg2
from app.core.config import POSTGRES_URL

def get_pg_connection():
    """
    Connect to Neon Postgres.
    """
    if not POSTGRES_URL:
        raise Exception("POSTGRES_URL not set")

    return psycopg2.connect(POSTGRES_URL)