import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
import os
from dotenv import load_dotenv

# connect and create database
 
# load variables from .env
load_dotenv()

try:
    conn = psycopg2.connect(
        database = os.getenv('DB_NAME'),
        user = os.getenv('DB_USER'),
        host = os.getenv('DB_HOST'),
        port = os.getenv('DB_PORT'),
        password = os.getenv('DB_PASS')
    )
    
    print("Database connected succesfully")

except Exception as e:
    print(f"Database connection failed: {e}.")
    exit()

conn.autocommit = True # transaction exectuter 
cur = conn.cursor() # create cursor --> messager between Python and database --> for sending SQL and recieving results back

DB_NAME = os.getenv("DB_NAME")

# create entur_tracker database 
with conn.cursor() as cur:
    cur.execute(f"SELECT 1 FROM pg_database WHERE datname = '{DB_NAME}'")
    if not cur.fetchone():
        cur.execute(f"CREATE DATABASE {DB_NAME}")
        print(f"Database '{DB_NAME}' created.")
    else:
        print(f"Database '{DB_NAME}' already exists")

cur.close()
conn.close()

# connect to enTur_tracker and create table
conn = psycopg2.connect(
    database = "postgres",
    user = os.getenv('DB_USER'),
    host = os.getenv('DB_HOST'),
    port = os.getenv('DB_PORT'),
    password = os.getenv('DB_PASS')
    )

cur = conn.cursor()

# create table for enTur tracker
cur.execute("""
    CREATE TABLE IF NOT EXISTS departures (
        id            SERIAL PRIMARY KEY,
        fetched_at    TIMESTAMPTZ DEFAULT NOW(),
        stop_name     VARCHAR(100),
        destination   VARCHAR(100),
        aimed_time    TIMESTAMPTZ,
        expected_time TIMESTAMPTZ,
        delay_seconds NUMERIC,
        delay_minutes NUMERIC
    )
""")

conn.commit()
cur.close()
conn.close()

print("enTur table created.")