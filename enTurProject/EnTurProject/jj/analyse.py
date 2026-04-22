import pandas as pd
import psycopg2 
from tabulate import tabulate
import os
from dotenv import load_dotenv

# Connect to database

# load variables from .env
load_dotenv()
    
conn = psycopg2.connect(
    database = os.getenv('DB_NAME'),
    user = os.getenv('DB_USER'),
    host = os.getenv('DB_HOST'),
    port = os.getenv('DB_PORT'),
    password = os.getenv('DB_PASS')
    )
    

df = pd.read_sql("SELECT * FROM departures ORDER BY fetched_at DESC", conn)
conn.close()

print(tabulate(df, headers=df.head(), tablefmt="grid"))