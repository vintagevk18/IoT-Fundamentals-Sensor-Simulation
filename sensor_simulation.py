import random
import time

print("Temperature and Humidity Sensor Simulation")

for i in range(10):
    temperature = round(random.uniform(20, 35), 2)
    humidity = round(random.uniform(40, 90), 2)

    print(f"Reading {i+1}")
    print(f"Temperature: {temperature} °C")
    print(f"Humidity: {humidity} %")
    print("-" * 30)

    time.sleep(1)