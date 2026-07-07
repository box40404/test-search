import os
from dotenv import load_dotenv

load_dotenv()

DB_ENGINE = "postgresql"
DB_DRIVER = "asyncpg"

PG_USER = os.getenv("POSTGRES_USER")
PG_PASS = os.getenv("POSTGRES_PASSWORD")
PG_HOST = os.getenv("POSTGRES_HOST")
PG_PORT = os.getenv("POSTGRES_PORT")
PG_DBNAME = os.getenv("POSTGRES_DB")

DB_CONN = f"{DB_ENGINE}+{DB_DRIVER}://{PG_USER}:{PG_PASS}@{PG_HOST}:{PG_PORT}/{PG_DBNAME}"

ES_INDEX = os.getenv("ELASTICSEARCH_INDEX")
ES_HOST = os.getenv("ELASTICSEARCH_HOST")
ES_PORT = os.getenv("ELASTICSEARCH_PORT")

ES_CONN = f"http://{ES_HOST}:{ES_PORT}"