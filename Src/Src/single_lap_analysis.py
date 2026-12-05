import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("Data/lap9.csv", skiprows=14)
lap9 = data[data["Lap Number"]== 9.0]
distance = pd.to_numeric(lap9["Lap Distance"], errors="coerce")
speed = pd.to_numeric(lap9["Ground Speed"], errors="coerce")
throttle = pd.to_numeric(lap9["Throttle Pos"], errors="coerce")
brake = pd.to_numeric(lap9["Brake Pos"], errors="coerce")

valid = (distance.notna() & speed.notna() & throttle.notna() & brake.notna())






distance = distance[valid]
speed = speed[valid]
throttle = throttle[valid]
brake = brake[valid]

fig, ax = plt.subplots(3, 1, figsize=(12, 10))

ax[0].plot(distance, speed)
ax[0].set_title("Lap 9 Speed Trace")
ax[0].set_ylabel("Speed")

ax[1].plot(distance, throttle)
ax[1].set_title("Throttle Trace")
ax[1].set_ylabel("Throttle (%)")

ax[2].plot(distance, brake)
ax[2].set_title("Lap 9 Brake Trace")
ax[2].set_ylabel("Brake (%)")
ax[2].set_xlabel("Distance (m)")

plt.tight_layout()
plt.show()