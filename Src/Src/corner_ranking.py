
import pandas as pd
data = pd.read_csv("Data/lap9.csv", skiprows=14)
lap9 = data[data["Lap Number"] == 9.0]
distance = pd.to_numeric(lap9["Lap Distance"], errors="coerce")
speed = pd.to_numeric(lap9["Ground Speed"], errors="coerce")
brake = pd.to_numeric(lap9["Brake Pos"], errors="coerce")
throttle = pd.to_numeric(lap9["Throttle Pos"], errors="coerce")
valid = (distance.notna() & speed.notna() & brake.notna() & throttle.notna())
distance = distance[valid].reset_index(drop=True)
speed = speed[valid].reset_index(drop=True)
brake = brake[valid].reset_index(drop=True)
throttle = throttle[valid].reset_index(drop=True)                   
# Detect Braking Zones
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
# Merge Nearby Braking Zones
merged = []
current_start, current_end = zones[0]
for start, end in zones[1:]:
    if start - current_end < 100:
        current_end = end
    else:
        merged.append((current_start, current_end))
        current_start, current_end = start, end
merged.append((current_start, current_end))
#Corner Report
print("\n========== Corner Performance Report ==========\n")
corner_results = []
for i, (start, end) in enumerate(merged, start=1):
    corner_mask = (distance >= start) & (distance <= end)
    corner_distance = distance[corner_mask]
    corner_speed = speed[corner_mask]
    corner_brake = brake[corner_mask]
    # Apex = minimum speed point
    apex_index = corner_speed.idxmin()
    min_speed = corner_speed.min()
    apex_distance = distance.iloc[apex_index]
    peak_brake = corner_brake.max()
    #throttle pickup = first point after apex where throttle > 10%
    throttle_after_apex = throttle.iloc[apex_index:]
    pickup_mask = throttle_after_apex > 10
    if pickup_mask.any():
        throttle_pickup_index = pickup_mask.idxmax()
        throttle_pickup_distance = distance.iloc[throttle_pickup_index]
        throttle_delay = throttle_pickup_distance - apex_distance
    else:
        throttle_pickup_distance = None
        throttle_delay = None
    print(f"Corner {i}: ")
    print("-" * 40)
    print(f"Start: {round(start)} m, End: {round(end)} m")
    print(f"Minimum Speed: " f"{round(min_speed)} km/h")
    print(f"Peak Brake: " f"{round(peak_brake)} m")
    print(f"Apex Location: " f"{round(apex_distance)} m")
    if throttle_pickup_distance is not None:
        print(f"Throttle Pickup: " f"{round(throttle_pickup_distance)} m")
        print(f"Throttle Delay: " f"{round(throttle_delay)} m")
        corner_results.append({"corner": i,"throttle_delay": throttle_delay,"min_speed": min_speed})
    print()


print("\n========== Corner Ranking ==========\n")
corner_results.sort(key=lambda x: x["throttle_delay"], reverse=True)
for rank, result in enumerate(corner_results, start=1):
    print(f"{rank}. Corner {result['corner']}")
    print(f"Throttle Delay: " f"{round(result['throttle_delay'])} m")
    print(f"Min Speed: " f"{round(result['min_speed'])} km/h")