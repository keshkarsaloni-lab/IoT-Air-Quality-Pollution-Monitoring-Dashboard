import random
import time
from datetime import datetime

from data_logger import save_to_csv
from aqi_calculator import get_aqi_status
from alert_system import get_alert_message


def generate_sensor_data():
    """
    Generate virtual sensor readings
    """

    return {
        "timestamp": datetime.now(),

        "aqi": random.randint(0, 500),

        "temperature": round(
            random.uniform(20, 40), 2
        ),

        "humidity": round(
            random.uniform(30, 90), 2
        ),

        "gas_level": random.randint(
            50, 1000
        ),

        "smoke_level": random.randint(
            0, 100
        )
    }


def display_sensor_data(data):

    aqi_status = get_aqi_status(
        data["aqi"]
    )

    alert_message = get_alert_message(
        data["aqi"]
    )

    print("\n" + "=" * 50)
    print("AIR QUALITY MONITORING SYSTEM")
    print("=" * 50)

    print(f"Timestamp   : {data['timestamp']}")

    print(f"AQI         : {data['aqi']}")
    print(f"Status      : {aqi_status}")

    print(f"Temperature : {data['temperature']} °C")
    print(f"Humidity    : {data['humidity']} %")
    print(f"Gas Level   : {data['gas_level']} ppm")
    print(f"Smoke Level : {data['smoke_level']} %")

    print("\nALERT")
    print("-" * 50)
    print(alert_message)


if __name__ == "__main__":

    while True:

        sensor_data = generate_sensor_data()

        display_sensor_data(sensor_data)

        save_to_csv(sensor_data)

        time.sleep(5)