import psycopg

DB_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "dbname": "belonet",
    "user": "postgres",
    "password": "123456",
}

def get_connection():
    return psycopg.connect(**DB_CONFIG)