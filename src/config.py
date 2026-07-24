from urllib.parse import quote_plus

# ===========================
# DATABASE CONFIGURATION
# ===========================

DB_USER = "postgres"

DB_PASSWORD = quote_plus("Rupesh@12")

DB_HOST = "localhost"

DB_PORT = "5432"

DB_NAME = "retail_demand_forecasting"

DATABASE_URL = (
    f"postgresql+psycopg2://"
    f"{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)