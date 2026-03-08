import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()


def get_env(name: str, default: str | None = None) -> str | None:
    """Read environment variable."""
    return os.getenv(name, default)


APP_ENV = get_env("APP_ENV", "local")

API_KEY = get_env("API_KEY", "")
API_KEY_ENABLED = get_env("API_KEY_ENABLED", "false").lower() == "true"

POSTGRES_URL = get_env("POSTGRES_URL")
TIDB_URL = get_env("TIDB_URL")
MONGO_URL = get_env("MONGO_URL")
REDIS_URL = get_env("REDIS_URL")

NEO4J_URI = get_env("NEO4J_URI")
NEO4J_USER = get_env("NEO4J_USER")
NEO4J_PASSWORD = get_env("NEO4J_PASSWORD")