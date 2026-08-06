import sqlite3
import os

# Get project root folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

DB_PATH = os.path.join(BASE_DIR, "data", "telemetry.db")

connection = sqlite3.connect(DB_PATH)

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS telemetry (

    time TEXT,
    device_id TEXT,
    device_name TEXT,
    temperature REAL,
    voltage REAL,
    current REAL,
    battery REAL,
    status TEXT,
    prediction TEXT

)
""")

connection.commit()
connection.close()

print("Database created successfully!")
print(DB_PATH)