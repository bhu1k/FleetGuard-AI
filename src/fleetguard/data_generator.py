
"""
Generate synthetic GPS data for FleetGuard AI.
"""

import random
from datetime import datetime, timezone


def generate_vehicle_data(num_vehicles=5):
    """
    Generate simulated GPS information for fleet vehicles.
    """

    vehicles = []

    for number in range(1, num_vehicles + 1):

        speed = random.randint(0, 100)

        if speed == 0:
            status = "stopped"
        else:
            status = "moving"

        vehicle = {
            "vehicle_id": f"VH{number:03d}",
            "latitude": round(random.uniform(24.40, 24.50), 6),
            "longitude": round(random.uniform(54.30, 54.45), 6),
            "speed_kmh": speed,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "status": status
        }

        vehicles.append(vehicle)

    return vehicles
