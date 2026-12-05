import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("Data/lap9.csv", skiprows=14)

lap9 = data[data["Lap Number"] == 9.0]
distance = pd.to_numeric(lap9["Lap Distance"], errors="coerce")
brake = pd.to_numeric(lap9["Brake Pos"], errors="coerce")
speed = pd.to_numeric(lap9["Ground Speed"], errors="coerce")

valid = (distance.notna() & brake.notna() & speed.notna())

distance = distance[valid].reset_index(drop=True)
brake = brake[valid].reset_index(drop=True)
speed = speed[valid].reset_index(drop=True)

braking = brake > 20
zones = []
in_zone = False

for i in range(len(braking)):
    if braking.iloc[i] and not in_zone:
        start = distance.iloc[i]
        in_zone = True
    elif not braking.iloc[i] and in_zone:
        end = distance.iloc[i]
        zones.append((start, end))
        in_zone = False
plt.figure(figsize=(12, 6))
plt.plot(distance, speed, label="Ground Speed")
for start, end in zones:
    plt.axvline(x=start, color='red', linestyle='--', alpha=0.7)
plt.title("Lap 9 Braking zone Detection")
plt.xlabel("Lap Distance")
plt.ylabel("Ground Speed")
plt.legend()
plt.show()