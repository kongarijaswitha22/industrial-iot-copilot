import csv
import os
from datetime import datetime


def save_to_csv(device):

    filename = "data/telemetry.csv"

    # Create the data folder if it doesn't exist
    os.makedirs("data", exist_ok=True)

    # Check if the file already exists
    file_exists = os.path.isfile(filename)

    with open(filename, "a", newline="") as file:

        writer = csv.writer(file)

        # Write the header only once
        if not file_exists:
            writer.writerow([
                "Time",
                "Device ID",
                "Device Name",
                "Temperature",
                "Voltage",
                "Current",
                "Battery",
                "Status"
            ])

        # Write one row of sensor data
        writer.writerow([
            datetime.now().strftime("%H:%M:%S"),
            device.device_id,
            device.device_name,
            device.temperature,
            device.voltage,
            device.current,
            device.battery,
            device.status
        ])