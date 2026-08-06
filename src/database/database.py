import sqlite3

connection = sqlite3.connect("data/telemetry.db")

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS telemetry (

    time TEXT,
    device_id TEXT,
    device_name TEXT,
    temperature INTEGER,
    voltage INTEGER,
    current INTEGER,
    battery INTEGER,
    status TEXT

)
""")

connection.close()

print("Telemetry table created successfully!")

