## 🌍 IoT-Based Air Quality & Pollution Monitoring Dashboard

## Overview

The IoT-Based Air Quality & Pollution Monitoring Dashboard is a smart environmental monitoring system designed to measure and analyze air quality conditions in real time. The project simulates IoT sensors using Python and visualizes environmental data through an interactive Streamlit dashboard.

The system monitors:

- Air Quality Index (AQI)
- Temperature
- Humidity
- Gas concentration
- Smoke level

Collected data is stored in CSV format, analyzed automatically, and displayed through charts, alerts, and reports.

---

## Problem Statement

Air pollution has become a major environmental and public health concern worldwide. Traditional air quality monitoring stations are expensive and difficult to deploy at scale.

This project aims to provide a low-cost IoT-inspired monitoring solution capable of:

- Tracking air quality conditions
- Detecting pollution levels
- Generating alerts
- Logging environmental data
- Visualizing trends through dashboards

The project demonstrates how IoT systems can be used for environmental monitoring, smart cities, industrial safety, and public health applications.

---

## Components Used

Software Components

- Python 3
- Streamlit
- Pandas
- Plotly
- NumPy
- VS Code
- Git & GitHub

Simulated Sensors

- MQ135 Air Quality Sensor (Simulated)
- MQ2 Smoke Sensor (Simulated)
- DHT11 Temperature & Humidity Sensor (Simulated)

Hardware Components (Reference Architecture)

- ESP32
- MQ135
- MQ2
- DHT11/DHT22
- Buzzer
- LED Indicators
- OLED Display (Optional)

---

## System Architecture

Virtual Sensors
(MQ135, MQ2, DHT11)
          │
          ▼

Sensor Simulator
          │
          ▼

AQI Classification Engine
          │
          ▼

Alert System
          │
          ▼

CSV Data Logger
          │
          ▼

Analytics Engine
          │
          ▼

Streamlit Dashboard
          │
          ▼

Reports & Visualization

---

## Features

Air Quality Monitoring

- Simulates real-time AQI readings
- Simulates pollution levels
- Simulates gas concentration

Environmental Monitoring

- Temperature monitoring
- Humidity monitoring

AQI Classification

Categories:

- Good
- Moderate
- Poor
- Very Poor
- Hazardous

Alert System

Generates:

- Safe alerts
- Warning alerts
- High pollution alerts
- Hazardous air quality alerts

Data Logging

Stores readings in CSV format.

Dashboard Analytics

Provides:

- AQI Trend Chart
- Temperature Trend Chart
- Humidity Trend Chart
- Pollution Distribution Pie Chart
- Statistics Summary
- Historical Data Table

Report Generation

Creates environmental reports automatically.

---

## 📁 Project Structure

```

IoT-Air-Quality-Pollution-Monitoring-Dashboard/
│
├── dashboard/
│   └── app.py
│
├── data/
│   └── air_quality_data.csv
│
├── docs/
│
├── reports/
│   └── summary_report.txt
│
├── screenshots/
│   ├── Air_Monitoring_dashboard.png
│   ├── aqi_trend.png
│   ├── historical_data.png
│   ├── humidity_trend.png
│   ├── pollution_category_summary.png
│   ├── statistics_summary.png
│   └── temperature_trend.png
│
├── src/
│   ├── alert_system.py
│   ├── aqi_calculator.py
│   ├── config.py
│   ├── data_logger.py
│   ├── report_generator.py
│   └── sensor_simulator.py
│
├── tests/
│
├── .gitignore
├── README.md
└── requirements.txt

```

---

## Installation & Setup

Clone Repository

git clone https://github.com/keshkarsaloni-lab/IoT-Air-Quality-Pollution-Monitoring-Dashboard.git
cd IoT-Air-Quality-Pollution-Monitoring-Dashboard

Install Dependencies

pip install -r requirements.txt

---

## Execution

Step 1: Generate Sensor Data

python src/sensor_simulator.py

This will:

- Generate virtual sensor values
- Classify AQI
- Trigger alerts
- Save readings to CSV

---

Step 2: Generate Report

python src/report_generator.py

This will generate:

reports/summary_report.txt

---

Step 3: Launch Dashboard

streamlit run dashboard/app.py

---

## Dashboard

The Streamlit dashboard provides:

KPI Cards

- AQI
- Temperature
- Humidity
- Gas Level

Alert Banner

Displays current pollution alerts.

Charts

- AQI Trend
- Temperature Trend
- Humidity Trend

Analytics

- Average AQI
- Maximum AQI
- Minimum AQI
- Pollution Distribution

Report Download

Users can download generated reports directly from the dashboard.

---

## Sample Output

Sensor Output

AQI: 318
Status: Hazardous

Temperature: 20.2 °C
Humidity: 48.6 %

Gas Level: 582 ppm

Alert:
Hazardous Air Quality Detected

---

CSV Output

timestamp,aqi,temperature,humidity,gas_level,smoke_level

2026-06-14 13:20:32,318,20.2,48.6,582,61

---

## Screenshots

### Dashboard Home
![Dashboard](screenshots/Air_Monitoring_dashboard.png)

### AQI Trend
![AQI Trend](screenshots/aqi_trend.png)

### Temperature Trend
![Temperature](screenshots/temperature_trend.png)

### Humidity Trend
![Humidity](screenshots/humidity_trend.png)

### Statistics Summary
![Statistics](screenshots/statistics_summary.png)

### Pollution Category Summary
![Pollution Summary](screenshots/pollution_category_summary.png)

### Historical Data
![Historical Data](screenshots/historical_data.png)

---

## Future Improvements

- Real ESP32 integration
- ThingSpeak cloud integration
- Blynk mobile dashboard
- MQTT communication
- Email/SMS alerts
- PDF report generation
- Machine Learning based AQI prediction
- Real sensor calibration
- Mobile application support

---

## Learning Outcomes

Through this project, the following concepts were learned:

- Internet of Things (IoT)
- Environmental Monitoring Systems
- Sensor Data Processing
- AQI Classification
- Python Programming
- Data Logging
- Streamlit Dashboard Development
- Data Visualization
- Report Generation
- Git & GitHub Project Management
- Software-Based IoT Simulation

---

## Author

Saloni Keshkar

---