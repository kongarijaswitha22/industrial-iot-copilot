import sqlite3

def read_telemetry():

    print("Function Started")

    connection = sqlite3.connect("data/telemetry.db")
    print("Database Connected")

    cursor = connection.cursor()

    cursor.execute("""
SELECT * FROM telemetry
WHERE status = ?
""", ("Critical",))
    print("Query Executed")

    rows = cursor.fetchall()

    print("Number of rows:", len(rows))

    for row in rows:
     print("-" * 50)
    print("Time        :", row[0])
    print("Device ID   :", row[1])
    print("Device Name :", row[2])
    print("Temperature :", row[3], "°C")
    print("Voltage     :", row[4], "V")
    print("Current     :", row[5], "A")
    print("Battery     :", row[6], "%")
    print("Status      :", row[7])

    connection.close()
    print("Database Closed")


read_telemetry()