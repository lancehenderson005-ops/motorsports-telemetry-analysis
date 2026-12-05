import pandas as pd

# ==========================================
# LOAD TELEMETRY
# ==========================================

data = pd.read_csv("Data/lap9.csv", skiprows=14)

lap9 = data[data["Lap Number"] == 9.0]

distance = pd.to_numeric(
    lap9["Lap Distance"],
    errors="coerce"
)

speed = pd.to_numeric(
    lap9["Ground Speed"],
    errors="coerce"
)

brake = pd.to_numeric(
    lap9["Brake Pos"],
    errors="coerce"
)

throttle = pd.to_numeric(
    lap9["Throttle Pos"],
    errors="coerce"
)

valid = (
    distance.notna()
    & speed.notna()
    & brake.notna()
    & throttle.notna()
)

distance = distance[valid].reset_index(drop=True)
speed = speed[valid].reset_index(drop=True)
brake = brake[valid].reset_index(drop=True)
throttle = throttle[valid].reset_index(drop=True)

# ==========================================
# DETECT BRAKING ZONES
# ==========================================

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
# MERGE CLOSE BRAKING ZONES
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
# CORNER ANALYSIS
# ==========================================

corner_results = []

print("\n========== DRIVER COACHING REPORT ==========\n")

for i, (start, end) in enumerate(
    merged,
    start=1
):

    corner_mask = (
        (distance >= start)
        & (distance <= end)
    )

    corner_distance = distance[corner_mask]
    corner_speed = speed[corner_mask]
    corner_brake = brake[corner_mask]

    min_speed = corner_speed.min()

    apex_index = corner_speed.idxmin()

    apex_distance = distance.iloc[apex_index]

    peak_brake = corner_brake.max()

    throttle_after_apex = throttle.iloc[
        apex_index:
    ]

    pickup_mask = (
        throttle_after_apex > 10
    )

    if pickup_mask.any():

        pickup_index = (
            pickup_mask.idxmax()
        )

        throttle_pickup_distance = (
            distance.iloc[pickup_index]
        )

        throttle_delay = (
            throttle_pickup_distance
            - apex_distance
        )

    else:

        throttle_pickup_distance = None
        throttle_delay = 0

    corner_results.append(
        {
            "corner": i,
            "min_speed": min_speed,
            "peak_brake": peak_brake,
            "throttle_delay": throttle_delay
        }
    )

# ==========================================
# RANK CORNERS
# ==========================================

corner_results.sort(
    key=lambda x: x["throttle_delay"],
    reverse=True
)
slowest_corner = min(
    corner_results,
    key=lambda x: x["min_speed"]
)

highest_brake_corner = max(
    corner_results,
    key=lambda x: x["peak_brake"]
)

largest_delay_corner = max(
    corner_results,
    key=lambda x: x["throttle_delay"]
)

print("\n========== SESSION SUMMARY ==========\n")

print("Track: Watkins Glen Boot")
print("Car: 2026 IndyCar")
print("Lap: 9\n")

print(
    f"Corners Detected: "
    f"{len(corner_results)}"
)

print()

print(
    f"Slowest Corner: "
    f"Corner {slowest_corner['corner']}"
)

print(
    f"Minimum Speed: "
    f"{round(slowest_corner['min_speed'])} km/h"
)

print()

print(
    f"Highest Brake Demand: "
    f"Corner {highest_brake_corner['corner']}"
)

print(
    f"Peak Brake: "
    f"{round(highest_brake_corner['peak_brake'])}%"
)

print()

print(
    f"Largest Throttle Delay: "
    f"Corner {largest_delay_corner['corner']}"
)

print(
    f"Throttle Delay: "
    f"{round(largest_delay_corner['throttle_delay'])} m"
)

print()
# ==========================================
# COACHING OUTPUT
# ==========================================

priority_corner = corner_results[0]

print(
    f"Priority Corner: "
    f"Corner {priority_corner['corner']}"
)

print(
    f"Throttle Delay: "
    f"{round(priority_corner['throttle_delay'])} m"
)

print(
    f"Minimum Speed: "
    f"{round(priority_corner['min_speed'])} km/h"
)

print(
    f"Peak Brake: "
    f"{round(priority_corner['peak_brake'])} %"
)

print("\nObservation:")

if priority_corner["throttle_delay"] > 50:

    print(
        "Throttle application occurs "
        "significantly later than the "
        "rest of the lap."
    )

elif priority_corner["throttle_delay"] > 25:

    print(
        "Moderate delay exists between "
        "the apex and throttle application."
    )

else:

    print(
        "Throttle application appears "
        "aggressive relative to the rest "
        "of the lap."
    )

print("\nRecommendation:")

if priority_corner["throttle_delay"] > 50:

    print(
        "Focus on earlier throttle "
        "application after the apex."
    )

elif priority_corner["throttle_delay"] > 25:

    print(
        "Experiment with slightly earlier "
        "power application during corner exit."
    )

else:

    print(
        "Throttle performance is already "
        "strong. Focus on braking consistency."
    )

# ==========================================
# FULL RANKING
# ==========================================

print("\n========== CORNER RANKING ==========\n")

for rank, result in enumerate(
    corner_results,
    start=1
):

    print(
        f"{rank}. Corner "
        f"{result['corner']}"
    )

    print(
        f"   Throttle Delay: "
        f"{round(result['throttle_delay'])} m"
    )

    print(
        f"   Min Speed: "
        f"{round(result['min_speed'])} km/h"
    )

    print(
        f"   Peak Brake: "
        f"{round(result['peak_brake'])} %"
    )

    print()
print("\n=============== Top Improvement Areas ===============\n")
# Longest Throttle Delay
worst_delay = max(
    corner_results,
    key=lambda x: x["throttle_delay"]
)
# Lowest Minimum Speed
slowest_corner = min(corner_results, key=lambda x: x["min_speed"])

# Highest Brake Demand
highest_brake = max(corner_results, key=lambda x: x["peak_brake"])
print("1. Throttle Application")
print(f"   Corner {worst_delay['corner']} has the longest throttle delay of {round(worst_delay['throttle_delay'])} m.")
print(" Opportunity: Earlier throttle pickup" "on corner exit")
print()

print("2. Slowest Corner")
print(f"   Corner {slowest_corner['corner']} has the lowest minimum speed of {round(slowest_corner['min_speed'])} km/h.")
print(" Opportunity: Improve corner entry and apex speed.")
print()

print("3. Highest Brake Demand")
print(f"   Corner {highest_brake['corner']} has the highest brake demand of {round(highest_brake['peak_brake'])}%.")
print(" Opportunity: Optimize braking technique and trail braking.")