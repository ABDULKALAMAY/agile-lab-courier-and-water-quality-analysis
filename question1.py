packages = [
    {"tracking_id": "PKG101", "destination_city": "Delhi", "delivery_status": "Delivered", "delivery_time": 3},
    {"tracking_id": "PKG102", "destination_city": "Mumbai", "delivery_status": "Pending", "delivery_time": 0},
    {"tracking_id": "PKG103", "destination_city": "Bengaluru", "delivery_status": "Delivered", "delivery_time": 7},
    {"tracking_id": "PKG104", "destination_city": "Chennai", "delivery_status": "Delivered", "delivery_time": 5},
    {"tracking_id": "PKG105", "destination_city": "Kolkata", "delivery_status": "Pending", "delivery_time": 0},
]


def analyze_packages(package_list):
    delivered_packages = [pkg for pkg in package_list if pkg["delivery_status"].lower() == "delivered"]
    pending_packages = [pkg for pkg in package_list if pkg["delivery_status"].lower() == "pending"]

    delivered_count = len(delivered_packages)
    pending_count = len(pending_packages)

    fastest_delivery = min(delivered_packages, key=lambda pkg: pkg["delivery_time"], default=None)

    average_time = (
        sum(pkg["delivery_time"] for pkg in delivered_packages) / delivered_count
        if delivered_count > 0
        else 0
    )

    slow_deliveries = [pkg for pkg in delivered_packages if pkg["delivery_time"] > 5]
    sorted_deliveries = sorted(delivered_packages, key=lambda pkg: pkg["delivery_time"])

    print("Courier Delivery Analysis")
    print("=" * 28)
    print(f"Delivered packages: {delivered_count}")
    print(f"Pending packages: {pending_count}")

    if fastest_delivery:
        print(
            f"Fastest delivery: {fastest_delivery['tracking_id']} to {fastest_delivery['destination_city']} "
            f"({fastest_delivery['delivery_time']} days)"
        )
    else:
        print("Fastest delivery: None")

    print(f"Average delivery time: {average_time:.2f} days")

    print("\nPackages delivered in more than 5 days:")
    if slow_deliveries:
        for pkg in slow_deliveries:
            print(
                f"- {pkg['tracking_id']} | {pkg['destination_city']} | {pkg['delivery_time']} days"
            )
    else:
        print("None")

    print("\nDeliveries sorted by delivery time:")
    for pkg in sorted_deliveries:
        print(
            f"- {pkg['tracking_id']} | {pkg['destination_city']} | {pkg['delivery_time']} days"
        )


if __name__ == "__main__":
    analyze_packages(packages)
