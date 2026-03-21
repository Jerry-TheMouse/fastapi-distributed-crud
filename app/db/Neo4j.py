from neo4j import GraphDatabase
from app.core.config import NEO4J_URI, NEO4J_USERNAME, NEO4J_PASSWORD

driver = None

def get_neo4j():
    global driver

    if driver is None:
        driver = GraphDatabase.driver(
            NEO4J_URI,
            auth=(NEO4J_USERNAME, NEO4J_PASSWORD)
        )

    return driver