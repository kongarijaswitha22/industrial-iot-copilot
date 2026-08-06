import random


class Device:

    def __init__(self, device_id, device_name):
        # Basic information
        self.device_id = device_id
        self.device_name = device_name

        # Initial sensor values
        self.temperature = random.randint(20, 55)
        self.voltage = random.randint(230, 240)
        self.current = random.randint(5, 15)
        self.battery = random.randint(70, 100)

        # Calculate initial health status
        self.check_status()

    def check_status(self):
        """Determine device health based on all sensors."""

        if (
            self.temperature > 80 or
            self.voltage < 215 or
            self.current > 18
        ):
            self.status = "Critical"

        elif (
            self.temperature > 60 or
            self.voltage < 225 or
            self.current > 15 or
            self.battery < 30
        ):
            self.status = "Warning"

        else:
            self.status = "Healthy"
            
    def predict_failure(self):
        """Predict possible device failures."""

        if self.temperature > 75:
         return "⚠ High risk of overheating"

        elif self.current > 17:
         return "⚠ Motor overload detected"

        elif self.voltage < 220:
         return "⚠ Power instability"

        elif self.battery < 25:
           return "⚠ Battery replacement needed"

        else:
           return "✅ Device operating normally"

    def update_sensor_values(self):
        """Simulate new sensor readings."""

        # Temperature stays between 20°C and 100°C
        self.temperature += random.choice([-1, 0, 1])
        self.temperature = max(20, min(100, self.temperature))

        # Voltage stays between 210V and 250V
        self.voltage += random.choice([-1, 0, 1])
        self.voltage = max(210, min(250, self.voltage))

        # Current stays between 5A and 20A
        self.current += random.choice([-1, 0, 1])
        self.current = max(5, min(20, self.current))

        # Battery slowly decreases
        self.battery -= random.choice([0, 1])

        # Recharge battery when it gets low
        if self.battery <= 20:
            self.battery = 100

        # Update health status
        self.check_status()
        self.prediction = self.predict_failure()

    def display_info(self):
        """Display device information."""

        print("=" * 50)
        print(f"Device ID   : {self.device_id}")
        print(f"Device Name : {self.device_name}")
        print(f"Temperature : {self.temperature} °C")
        print(f"Voltage     : {self.voltage} V")
        print(f"Current     : {self.current} A")
        print(f"Battery     : {self.battery} %")
        print(f"Status      : {self.status}")