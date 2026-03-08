import os
from neo4j import GraphDatabase, Driver


_driver: Driver | None = None


def connect() -> Driver:
    """Connect to Neo4j Aura and return a singleton driver."""
    global _driver
    if _driver is not None:
        return _driver

    uri = os.getenv("NEO4J_URI")
    user = os.getenv("NEO4J_USER")
    password = os.getenv("NEO4J_PASSWORD")

    if not uri or not user or not password:
        raise ValueError("NEO4J_URI/NEO4J_USER/NEO4J_PASSWORD is missing")

    _driver = GraphDatabase.driver(uri, auth=(user, password))
    return _driver


def ping() -> bool:
    """Return True if Neo4j connection works."""
    driver = connect()
    with driver.session() as session:
        row = session.run("RETURN 1 AS ok").single()
    return row is not None and row["ok"] == 1


def close() -> None:
    """Close Neo4j driver if open."""
    global _driver
    if _driver is not None:
        _driver.close()
        _driver = None