import pandas as pd
data = pd.read_csv("Data/lap9.csv", skiprows=14)
lap9 = data[data["Lap Number"] == 9.0]
distance = pd.to_numeric(lap9["Lap Distance"], errors="coerce")
brake = pd.to_numeric(lap9["Brake Pos"], errors="coerce")
valid = (distance.notna() & brake.notna())
distance = distance[valid].reset_index(drop=True)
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
# Merge close braking zones
merged = []
current_start, current_end = zones[0]
for start, end in zones[1:]:
    if start - current_end < 100:  # If the next zone starts within 100 meters of the current zone's end
        current_end = end  # Extend the current zone's end to the new zone's end
    else:
        merged.append((current_start, current_end))
        current_start, current_end = start, end
merged.append((current_start, current_end))
print("\Merged Corner Candidates:\n")
for i, (start, end) in enumerate(merged, start=1):
    print(f"Corner {i}: "
          f"{round(start)} m -> {round(end)} m")