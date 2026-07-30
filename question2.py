locations = [
    {"location_name": "North Park", "ph_value": 7.2, "turbidity": 2.1, "dissolved_oxygen": 8.5},
    {"location_name": "River Gate", "ph_value": 6.1, "turbidity": 4.7, "dissolved_oxygen": 5.2},
    {"location_name": "Lake View", "ph_value": 8.0, "turbidity": 3.0, "dissolved_oxygen": 7.8},
    {"location_name": "Canal Point", "ph_value": 5.8, "turbidity": 6.2, "dissolved_oxygen": 4.6},
]


def classify_water(ph_value, turbidity, dissolved_oxygen):
    if 6.5 <= ph_value <= 8.5 and turbidity <= 5 and dissolved_oxygen >= 5:
        return "Safe"
    return "Unsafe"


def analyze_water_quality(location_list):
    classified_locations = []
    for location in location_list:
        status = classify_water(
            location["ph_value"],
            location["turbidity"],
            location["dissolved_oxygen"],
        )
        classified_locations.append(
            {
                **location,
                "status": status,
            }
        )

    unsafe_locations = [loc for loc in classified_locations if loc["status"] == "Unsafe"]
    highest_dissolved_oxygen = max(
        classified_locations,
        key=lambda loc: loc["dissolved_oxygen"],
        default=None,
    )
    average_ph = (
        sum(loc["ph_value"] for loc in classified_locations) / len(classified_locations)
        if classified_locations
        else 0
    )
    sorted_by_turbidity = sorted(classified_locations, key=lambda loc: loc["turbidity"])

    print("Water Quality Analysis")
    print("=" * 24)
    print("Classification results:")
    for loc in classified_locations:
        print(
            f"- {loc['location_name']}: {loc['status']} (pH={loc['ph_value']}, Turbidity={loc['turbidity']}, DO={loc['dissolved_oxygen']})"
        )

    print("\nUnsafe locations:")
    if unsafe_locations:
        for loc in unsafe_locations:
            print(f"- {loc['location_name']}")
    else:
        print("None")

    if highest_dissolved_oxygen:
        print(
            f"\nHighest dissolved oxygen: {highest_dissolved_oxygen['location_name']} "
            f"({highest_dissolved_oxygen['dissolved_oxygen']})"
        )
    else:
        print("\nHighest dissolved oxygen: None")

    print(f"Average pH: {average_ph:.2f}")

    print("\nLocations sorted by turbidity:")
    for loc in sorted_by_turbidity:
        print(f"- {loc['location_name']}: {loc['turbidity']}")


if __name__ == "__main__":
    analyze_water_quality(locations)
