# enTur Delay Tracker

A data engineering project that fetches real-time public transport departure data 
from the enTur API and stores delay information in a local PostgreSQL database.

## Project structure
- `main.py` – fetches, transforms and stores data (step 1-3) -- on demand
- `setup_db.py` – creates database and table (run once) 
- `analyse.py` – reads and analyses data from the database (step 4)

## Setup
1. Install dependencies: `pip install -r requirements.txt`
2. Create a `.env` file based on `.env.example`
3. Run `setup_db.py` once to create the database
4. Run `main.py` to fetch and store data

## Tech stack
- Python
- PostgreSQL
- psycopg2
- pandas
- tabulate