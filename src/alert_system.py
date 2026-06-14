def get_alert_message(aqi):
    """
    Generate alert message based on AQI
    """

    if aqi <= 100:
        return "SAFE: Air quality is acceptable."

    elif aqi <= 200:
        return "WARNING: Air quality is becoming unhealthy."

    elif aqi <= 300:
        return "HIGH POLLUTION ALERT: Limit outdoor activities."

    else:
        return "DANGER: Hazardous air quality detected!"


if __name__ == "__main__":

    test_values = [50, 150, 250, 400]

    print("\nALERT SYSTEM TEST")
    print("-" * 40)

    for value in test_values:

        print(
            f"AQI {value} -> "
            f"{get_alert_message(value)}"
        )