import time

from src.simulator.device import Device
from src.logger.csv_logger import save_to_csv
from src.database.database_logger import insert_telemetry

# Create devices
motor = Device("M001", "Conveyor Motor")
pump = Device("M002", "Water Pump")
fan = Device("M003", "Cooling Fan")

while True:

    # Update sensor values
    motor.update_sensor_values()
    pump.update_sensor_values()
    fan.update_sensor_values()

    # Save data to CSV
    save_to_csv(motor)

    # Save data to Database
    insert_telemetry(motor)
    insert_telemetry(pump)
    insert_telemetry(fan)

    print("=" * 50)

    motor.display_info()
    print()

    pump.display_info()
    print()

    fan.display_info()

    print("=" * 50)

    # Wait for 2 seconds
    time.sleep(2)
