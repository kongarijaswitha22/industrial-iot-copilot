import csv
import matplotlib.pyplot as plt

time = []
temperature = []

with open("data/telemetry.csv", "r") as file:

    reader = csv.DictReader(file)

    for row in reader:

        time.append(row["Time"])
        temperature.append(int(row["Temperature"]))

plt.plot(time, temperature, marker="o", linewidth=2)

plt.title("Motor Temperature")

plt.xlabel("Time")

plt.ylabel("Temperature (°C)")

plt.grid(True)

plt.xticks(rotation=45)

plt.tight_layout()

plt.show()