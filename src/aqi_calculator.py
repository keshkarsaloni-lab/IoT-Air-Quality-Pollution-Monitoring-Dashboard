def get_aqi_status(aqi):
    """
    Convert AQI value into pollution category
    """

    if aqi <= 50:
        return "Good"

    elif aqi <= 100:
        return "Moderate"

    elif aqi <= 200:
        return "Poor"

    elif aqi <= 300:
        return "Very Poor"

    else:
        return "Hazardous"


if __name__ == "__main__":

    test_values = [25, 75, 150, 250, 400]

    print("\nAQI CATEGORY TEST")
    print("-" * 30)

    for value in test_values:
        print(
            f"AQI: {value} → {get_aqi_status(value)}"
        )