import pandas as pd


def generate_report():
    """
    Generate basic statistics report
    """

    df = pd.read_csv(
        "data/air_quality_data.csv"
    )

    report = {
        "total_records": len(df),

        "average_aqi":
        round(df["aqi"].mean(), 2),

        "maximum_aqi":
        int(df["aqi"].max()),

        "minimum_aqi":
        int(df["aqi"].min()),

        "average_temperature":
        round(
            df["temperature"].mean(),
            2
        ),

        "average_humidity":
        round(
            df["humidity"].mean(),
            2
        )
    }

    return report


def pollution_summary(df):
    """
    Generate AQI category summary
    """

    summary = {

        "Good":
        len(
            df[df["aqi"] <= 50]
        ),

        "Moderate":
        len(
            df[
                (df["aqi"] > 50)
                &
                (df["aqi"] <= 100)
            ]
        ),

        "Poor":
        len(
            df[
                (df["aqi"] > 100)
                &
                (df["aqi"] <= 200)
            ]
        ),

        "Very Poor":
        len(
            df[
                (df["aqi"] > 200)
                &
                (df["aqi"] <= 300)
            ]
        ),

        "Hazardous":
        len(
            df[df["aqi"] > 300]
        )
    }

    return summary


def save_report(report):
    """
    Save report to text file
    """

    with open(
        "reports/summary_report.txt",
        "w",
        encoding="utf-8"
    ) as file:

        for key, value in report.items():

            file.write(
                f"{key}: {value}\n"
            )


if __name__ == "__main__":

    df = pd.read_csv(
        "data/air_quality_data.csv"
    )

    report = generate_report()

    print("\nAIR QUALITY REPORT")
    print("-" * 40)

    for key, value in report.items():

        print(
            f"{key}: {value}"
        )

    summary = pollution_summary(df)

    print("\nPOLLUTION SUMMARY")
    print("-" * 40)

    for key, value in summary.items():

        print(
            f"{key}: {value}"
        )

    save_report(report)

    print(
        "\nReport saved successfully!"
    )