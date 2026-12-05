import pandas as pd
data = pd.read_csv("Data/lap9.csv", skiprows=14)
lap9 = data[data["Lap Number"] == 9.0]
distance = pd.to_numeric(lap9["Lap Distance"], errors="coerce")
speed = pd.to_numeric(lap9["Ground Speed"], errors="coerce")
throttle = pd.to_numeric(lap9["Throttle Pos"], errors="coerce")

valid = (distance.notna() & speed.notna() & throttle.notna())
distance = distance[valid].reset_index(drop=True)
speed = speed[valid].reset_index(drop=True)
throttle = throttle[valid].reset_index(drop=True)

braking = throttle < 20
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
merged.append((current_start, current_end))
print("\nThrottle Reapplication analysis:\n")
for i, (start, end) in enumerate(merged, start=1):
    corner_mask = (distance >= start) & (distance <= end)
    corner_speed = speed[corner_mask]
    min_speed_index = corner_speed.idxmin()
    throttle_after_apex = throttle[min_speed_index:]
    throttle_pickup = (throttle_after_apex > 10).idxmax()
    throttle_distance = distance.iloc[throttle_pickup]
    print(f"Corner {i}: "
          f"Throttle Pickup at "f"{round(throttle_distance)} m")
          