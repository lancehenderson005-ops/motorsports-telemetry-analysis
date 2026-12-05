import pandas as pd

data = pd.read_csv("Data/lap9.csv", skiprows=14)

lap9 = data[data["Lap Number"] == 9.0]

distance = pd.to_numeric(lap9["Lap Distance"], errors="coerce")
speed = pd.to_numeric(lap9["Ground Speed"], errors="coerce")
brake = pd.to_numeric(lap9["Brake Pos"], errors="coerce")

valid = (distance.notna() & brake.notna())
distance = distance[valid].reset_index(drop=True)
brake = brake[valid].reset_index(drop=True)

braking = brake > 20

zones = []
in_zone = False

for i in range(len(braking)):

    if braking[i] and not in_zone:
        start = distance[i]
        in_zone = True
    elif not braking[i] and in_zone:
        end = distance[i]
        zones.append((start, end))
        in_zone = False


print("detected Braking Zones:\n")

for i, (start, end) in enumerate(zones, start=1):
    print(f"Zone {i}: "
          f"{round(start)} m -> {round(end)} m")
          