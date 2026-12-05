import pandas as pd

# ==========================================
# LOAD DATA
# ==========================================

data = pd.read_csv(
    "Data/lap9.csv",
    skiprows=14
)

lap4 = data[data["Lap Number"] == 4.0]
lap9 = data[data["Lap Number"] == 9.0]

# ==========================================
# CLEAN DATA
# ==========================================

for lap in [lap4, lap9]:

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

    lap["Throttle Pos"] = pd.to_numeric(
        lap["Throttle Pos"],
        errors="coerce"
    )

# ==========================================
# DETECT CORNERS FROM LAP 9
# ==========================================

distance = lap9["Lap Distance"].reset_index(drop=True)
brake = lap9["Brake Pos"].reset_index(drop=True)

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
# THROTTLE DELAY FUNCTION
# ==========================================

def get_throttle_delay(
    lap,
    corner_start,
    corner_end
):

    distance = lap["Lap Distance"]
    speed = lap["Ground Speed"]
    throttle = lap["Throttle Pos"]

    corner_mask = (
        (distance >= corner_start)
        &
        (distance <= corner_end)
    )

    corner_speed = speed[corner_mask]

    if len(corner_speed) == 0:
        return None

    apex_index = corner_speed.idxmin()

    apex_distance = (
        distance.loc[apex_index]
    )

    throttle_after_apex = (
        throttle.loc[apex_index:]
    )

    pickup_mask = (
        throttle_after_apex > 10
    )

    if not pickup_mask.any():
        return None

    pickup_index = (
        pickup_mask.idxmax()
    )

    pickup_distance = (
        distance.loc[pickup_index]
    )

    return (
        pickup_distance
        - apex_distance
    )

# ==========================================
# COMPARISON REPORT
# ==========================================

print(
    "\n========== THROTTLE DELAY COMPARISON ==========\n"
)

for i, (start, end) in enumerate(
    merged,
    start=1
):

    lap4_delay = get_throttle_delay(
        lap4,
        start,
        end
    )

    lap9_delay = get_throttle_delay(
        lap9,
        start,
        end
    )

    if (
        lap4_delay is None
        or
        lap9_delay is None
    ):
        continue

    difference = (
        lap9_delay
        - lap4_delay
    )

    print(
        f"Corner {i}"
    )

    print(
        f"Lap 4 Delay: "
        f"{round(lap4_delay)} m"
    )

    print(
        f"Lap 9 Delay: "
        f"{round(lap9_delay)} m"
    )

    print(
        f"Difference: "
        f"{round(difference)} m"
    )

    print("-" * 40)