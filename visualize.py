import random
import matplotlib.pyplot as plt

temperature = [round(random.uniform(20,35),2) for i in range(10)]

plt.plot(temperature, marker='o')
plt.title("Temperature Sensor Data")
plt.xlabel("Reading Number")
plt.ylabel("Temperature (°C)")
plt.grid(True)

plt.show()