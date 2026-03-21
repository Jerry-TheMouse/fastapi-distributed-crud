from pymongo import MongoClient
from app.core.config import MONGO_URL

client = None

def get_mongo():
    global client

    if client is None:
        client = MongoClient(
            MONGO_URL,
            tls=True,
            tlsAllowInvalidCertificates=True  # 👈 IMPORTANT FIX
        )

    return client