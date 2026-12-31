import os
import psycopg
from dotenv import load_dotenv
from psycopg.rows import dict_row

load_dotenv()

def get_connection():
    return psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )


def insert_telemetry(device_id, temperature, humidity):
    with get_connection() as connection:
        with connection.cursor() as cursor:

            query = "INSERT INTO telemetry(device_id, temperature, humidity) VALUES (%s, %s, %s);"
            cursor.execute(query, (device_id, temperature, humidity))


def get_telemetry(limit: int = 100, device_id: str | None = None):
    with get_connection() as connection:
        with connection.cursor(row_factory=dict_row) as cursor:

            if device_id is not None:
                query = "SELECT * FROM telemetry WHERE device_id = %s ORDER BY timestamp DESC LIMIT %s;"
                cursor.execute(query, (device_id, limit))
            else:
                query = "SELECT * FROM telemetry ORDER BY timestamp DESC LIMIT %s;"
                cursor.execute(query,(limit,))
            rows = cursor.fetchall()
            return rows
