import os
from pymongo import MongoClient
from pymongo.database import Database


_client: MongoClient | None = None
_db: Database | None = None


def connect() -> Database:
    """Connect to MongoDB Atlas and return a database object."""
    global _client, _db
    if _db is not None:
        return _db

    url = os.getenv("MONGO_URL")
    if not url:
        raise ValueError("MONGO_URL is missing")

    _client = MongoClient(url)
    # Database is the path part of the URI: ...mongodb.net/<dbname>
    # pymongo reads it from the URI.
    _db = _client.get_default_database()
    if _db is None:
        raise ValueError("MongoDB URL must include a database name (e.g. .../schooldb)")
    return _db


def ping() -> bool:
    """Return True if MongoDB connection works."""
    db = connect()
    result = db.command("ping")
    return bool(result.get("ok", 0))


def close() -> None:
    """Close MongoDB client if open."""
    global _client, _db
    if _client is not None:
        _client.close()
    _client = None
    _db = None