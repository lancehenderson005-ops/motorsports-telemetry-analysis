import pandas as pd

# ==========================================
# LOAD DATA
# ==========================================

data = pd.read_csv(
    "Data/lap9.csv",
    skiprows=14
)

# ==========================================
# SELECT LAPS
# ==========================================

lap_a = data[data["Lap Number"] == 4.0]
lap_b = data[data["Lap Number"] == 9.0]

# ==========================================
# CLEAN DATA
# ==========================================

for lap in [lap_a, lap_b]:

    lap["Lap Distance"] = pd.to_numeric(
        lap["Lap Distance"],
        errors="coerce"
    )

    lap["Ground Speed"] = pd.to_numeric(
        lap["Ground Speed"],
        errors="coerce"
    )

    lap["Brake Pos"] = pd.to_numeric(
        lap["Brake Pos"],
        errors="coerce"
    )

# ==========================================
# DETECT CORNERS FROM LAP 9
# ==========================================

distance = lap_b["Lap Distance"].reset_index(drop=True)

brake = lap_b["Brake Pos"].reset_index(drop=True)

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

# ==========================================
# MERGE ZONES
# ==========================================

merged = []

current_start, current_end = zones[0]

for start, end in zones[1:]:

    if start - current_end < 100:
        current_end = end

    else:

        merged.append(
            (current_start, current_end)
        )

        current_start = start
        current_end = end

merged.append(
    (current_start, current_end)
)

# ==========================================
# COMPARE CORNERS
# ==========================================

print("\n========== LAP COMPARISON ==========\n")

for i, (start, end) in enumerate(
    merged,
    start=1
):

    lap4_corner = lap_a[
        (lap_a["Lap Distance"] >= start)
        &
        (lap_a["Lap Distance"] <= end)
    ]

    lap9_corner = lap_b[
        (lap_b["Lap Distance"] >= start)
        &
        (lap_b["Lap Distance"] <= end)
    ]

    lap4_min_speed = (
        lap4_corner["Ground Speed"]
        .min()
    )

    lap9_min_speed = (
        lap9_corner["Ground Speed"]
        .min()
    )

    diff = (
        lap9_min_speed
        - lap4_min_speed
    )

    print(
        f"Corner {i}"
    )

    print(
        f"Lap 4 Min Speed: "
        f"{round(lap4_min_speed)} km/h"
    )

    print(
        f"Lap 9 Min Speed: "
        f"{round(lap9_min_speed)} km/h"
    )

    print(
        f"Difference: "
        f"{round(diff,1)} km/h"
    )

    print("-" * 40)