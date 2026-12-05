corner_results = []
print("\n========== Corner Ranking ==========\n")
corner_results.sort(key=lambda x: x["throttle_delay"], reverse=True)
for rank, result in enumerate(corner_results, start=1):
    print(f"{rank}. Corner {result['corner']}")
    print(f"Throttle Delay: " f"{round(result['throttle_delay'])} m")
    print(f"Min Speen: " f"{round(result['min_speed'])} km/h