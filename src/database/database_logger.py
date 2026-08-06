import sqlite3
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DB_PATH = os.path.join(BASE_DIR, "data", "telemetry.db")


def insert_telemetry(device):

    connection = sqlite3.connect(DB_PATH)

    cursor = connection.cursor()

    cursor.execute("""
    INSERT INTO telemetry
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        datetime.now().strftime("%H:%M:%S"),
        device.device_id,
        device.device_name,
        device.temperature,
        device.voltage,
        device.current,
        device.battery,
        device.status,
        device.prediction
    ))

    connection.commit()
    connection.close()