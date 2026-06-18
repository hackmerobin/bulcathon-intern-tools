import os

ENV = os.getenv("ENV", "staging")
DB_HOST = os.getenv("DB_HOST")
DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")
ADMIN_TOKEN = os.getenv("ADMIN_TOKEN")
