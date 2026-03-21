import os
from dotenv import load_dotenv

load_dotenv()

APP_ENV = os.getenv("APP_ENV", "local")

API_KEY = os.getenv("API_KEY", "supersecret")
API_KEY_ENABLED = os.getenv("API_KEY_ENABLED", "false").lower() == "true"

POSTGRES_URL = os.getenv("POSTGRES_URL")
TIDB_URL = os.getenv("TIDB_URL")
MONGO_URL = os.getenv("MONGO_URL")
REDIS_URL = os.getenv("REDIS_URL")

NEO4J_URI = os.getenv("NEO4J_URI")
NEO4J_USERNAME = os.getenv("NEO4J_USERNAME")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD")