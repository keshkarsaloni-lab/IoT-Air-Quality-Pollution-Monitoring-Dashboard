import csv
import os


def save_to_csv(data):
    """
    Save sensor data to CSV file
    """

    file_path = "data/air_quality_data.csv"

    file_exists = os.path.isfile(file_path)

    with open(
        file_path,
        mode="a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        # Add header if file does not exist
        if not file_exists:
            writer.writerow([
                "timestamp",
                "aqi",
                "temperature",
                "humidity",
                "gas_level",
                "smoke_level"
            ])

        # Add sensor data row
        writer.writerow([
            data["timestamp"],
            data["aqi"],
            data["temperature"],
            data["humidity"],
            data["gas_level"],
            data["smoke_level"]
        ])