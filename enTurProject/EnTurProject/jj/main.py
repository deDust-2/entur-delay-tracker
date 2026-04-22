# Real-time delay tracker that fetches departure data from enTur API and stores in PostgreSQL

import json
import requests
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
import psycopg2
import os
from dotenv import load_dotenv

# url 
url = 'https://api.entur.io/journey-planner/v3/graphql'

# swagger
query = """ 
{
  stopPlace(id: "NSR:StopPlace:4000") {
    name
    estimatedCalls(numberOfDepartures: 30) {
      aimedDepartureTime
      expectedDepartureTime
      destinationDisplay {
        frontText
      }
    }
  }
}
"""

# Headers 
headers = {
    "Content-Type": "application/json",
    "ET-Client-Name": "data-engineering-project"
}


# POST request
response = requests.post(url=url, json={"query": query}, headers=headers)


# check HTTP Status 
if response.status_code == 200:
    data = response.json()
    calls = data["data"]["stopPlace"]["estimatedCalls"]
    stop_name = data["data"]["stopPlace"]["name"]

    # connect to enTur_tracker database and update departures table
    
    # load variables from .env
    load_dotenv()

    conn = psycopg2.connect(
    database = os.getenv('DB_NAME'),
    user = os.getenv('DB_USER'),
    host = os.getenv('DB_HOST'),
    port = os.getenv('DB_PORT'),
    password = os.getenv('DB_PASS')
)
    # create cursor
    cur = conn.cursor()

    # check for kværnerbyen line
    for i in calls:
        destination = i["destinationDisplay"]["frontText"]
        
        if destination == "Kværnerbyen":
            
            # define variables for delay calc 
            aimed = datetime.fromisoformat(i["aimedDepartureTime"])
            expected = datetime.fromisoformat(i["expectedDepartureTime"])

            # delay calc 
            delay = expected - aimed

            # delay in seconds (positive means late, negative means early)
            delay_seconds = delay.total_seconds()
            delay_minutes = round(delay_seconds / 60, 2) 

            print(f"Aimed departure: {aimed}, expected departure {expected} delay: {delay_seconds}seconds, {delay_minutes}minutes")
           
            # insert data into departures table
            cur.execute(
            """INSERT INTO departures(stop_name, destination, aimed_time, expected_time, delay_seconds, delay_minutes)
            VALUES (%s, %s, %s, %s, %s, %s)""",
            (stop_name, destination, aimed, expected, delay_seconds, delay_minutes)
          )

    conn.commit()
    cur.close()
    conn.close()           
else:
    print(f"Request failed with status code: {response.status_code}")
    print(response.text)

# Scheduler considered but not implemented  -- on demand
