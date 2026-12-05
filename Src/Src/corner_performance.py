import pandas as pd
data = pd.read_csv("Data/lap9.csv", skiprows=14)
lap9 = data[data["Lap Number"] == 9.0]
distance = pd.to_numeric(lap9["Lap Distance"], errors="coerce")
speed = pd.to_numeric(lap9["Ground Speed"], errors="coerce")
brake = pd.to_numeric(lap9["Brake Pos"], errors="coerce")
valid = (distance.notna() & brake.notna())
distance = distance[valid].reset_index(drop=True)
speed = speed[valid].reset_index(drop=True)
brake = brake[valid].reset_index(drop=True)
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
merged = []
current_start, current_end = zones[0]
for start, end in zones[1:]:
    if start - current_end < 100:
        current_end = end
    else:
        merged.append((current_start, current_end))
        current_start, current_end = start, end
print("\nCorner Metrics:\n")
for i, (start, end) in enumerate(merged, start=1):
    corner_speed = speed[(distance >= start) & (distance <= end)]
    corner_brake = brake[(distance >= start) & (distance <= end)]
    min_speed = corner_speed.min()
    peak_brake = corner_brake.max()
    print(f"Corner {i}: "
          f"{round(start)} m -> {round(end)} m ")
    print(f"Minimum Speed: {round(min_speed, 2)} km/h")
    print(f"Peak Brake: {round(peak_brake, 2)} %\n")