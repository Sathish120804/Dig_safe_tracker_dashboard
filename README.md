# DIGSAFE TRACKER

## AI-Based Illegal Mining Monitoring & Surveillance System

### Naan Mudhalvan – Niral Thiruvizha Project

Developed under the guidance of innovation-driven smart monitoring concepts for sustainable mining surveillance.

---

# Problem Statement

Illegal mining has become one of the major environmental and economic challenges in many regions. Unauthorized excavation and transportation of minerals cause:

* Environmental degradation
* Forest destruction
* Groundwater depletion
* Revenue loss to the government
* Unsafe transportation activities

Traditional monitoring systems mainly depend on manual inspections and checkpoints, which are inefficient for real-time surveillance.

There is a need for an intelligent, automated, AI-powered monitoring system capable of:

* Tracking mining vehicles in real time
* Detecting suspicious vehicle movement
* Monitoring restricted mining zones
* Alerting authorities instantly
* Reducing illegal transportation activities

---

# Proposed Solution

DigSafe Tracker is an AI-powered real-time surveillance platform developed to monitor mining transportation activities using GPS telemetry, anomaly detection, and cloud-based alert systems.

The system collects vehicle movement information such as:

* GPS coordinates
* Vehicle speed
* Travel timing
* Route deviation
* Trip frequency

Machine Learning algorithms analyze the movement behavior and identify suspicious activities automatically.

When abnormal behavior is detected, the system:

* Flags the vehicle as suspicious
* Displays alerts on the monitoring dashboard
* Highlights the vehicle on the live GPS map
* Sends real-time Telegram alerts to officers

---

# Objectives

* Detect illegal mining transportation activity
* Monitor mining vehicle routes
* Identify route deviations automatically
* Reduce manual surveillance dependency
* Implement AI-based anomaly detection
* Provide real-time officer alert notifications
* Create an interactive monitoring dashboard

---

# Key Features

## Real-Time GPS Tracking

Tracks mining vehicles using latitude and longitude coordinates.

## AI-Based Anomaly Detection

Uses Isolation Forest algorithm to identify abnormal vehicle behavior.

## Restricted Zone Monitoring

Detects vehicles entering unauthorized mining zones.

## Telegram Alert System

Automatically sends emergency alerts to officers.

## Interactive Dashboard

Displays:

* Vehicle statistics
* Suspicious activities
* Threat levels
* Live map monitoring

## Vehicle Validation

Checks proper vehicle number format before processing.

## Live Map Visualization

Shows:

* Approved mining zones
* Restricted mining zones
* Vehicle markers
* Real-time movement locations

---

# Technologies Used

| Technology       | Purpose               |
| ---------------- | --------------------- |
| Python           | Backend Development   |
| Streamlit        | Interactive Dashboard |
| Scikit-Learn     | Machine Learning      |
| Isolation Forest | Anomaly Detection     |
| Folium           | GPS Map Visualization |
| Pandas           | Data Processing       |
| Telegram Bot API | Real-Time Alerts      |

---

# Machine Learning Approach

## Algorithm Used

### Isolation Forest Algorithm

The project uses an unsupervised machine learning algorithm called Isolation Forest for anomaly detection.

---

# Why Isolation Forest?

Illegal mining data is highly unpredictable and difficult to label manually. Therefore, supervised learning methods are not suitable.

Isolation Forest works effectively for:

* detecting unusual patterns
* identifying abnormal routes
* monitoring suspicious behavior

---

# Features Used for AI Detection

The model analyzes:

| Feature    | Description              |
| ---------- | ------------------------ |
| Latitude   | Vehicle GPS location     |
| Longitude  | Vehicle GPS location     |
| Speed      | Vehicle movement speed   |
| Time       | Vehicle travel timing    |
| Trip Count | Number of repeated trips |

---

# How AI Detects Suspicious Activity

The AI model learns normal mining vehicle behavior patterns.

Vehicles are marked suspicious if they show:

* unusual route deviation
* restricted zone entry
* midnight movement
* abnormal low speed
* repeated transportation trips

---

# Working Flow

```text
Vehicle Data Entry
        ↓
GPS & Movement Data Collection
        ↓
Machine Learning Analysis
        ↓
Anomaly Detection
        ↓
Suspicious Activity Identification
        ↓
Dashboard Alert Generation
        ↓
Telegram Officer Notification
```

---

# System Architecture

## Input Layer

Vehicle GPS and movement details are entered into the dashboard.

## Processing Layer

Data is processed using:

* Pandas
* Isolation Forest Model

## Monitoring Layer

The dashboard visualizes:

* vehicle locations
* threat levels
* suspicious activities

## Notification Layer

Telegram API sends real-time alerts to officers.

---

# Sample Suspicious Activity

| Parameter      | Value      |
| -------------- | ---------- |
| Vehicle Number | TN99ZZ0001 |
| Latitude       | 11.7000    |
| Longitude      | 78.9000    |
| Speed          | 3 km/h     |
| Time           | 1 AM       |
| Zone           | Restricted |
| Trip Count     | 7          |

### Why It Becomes Suspicious

* Vehicle entered restricted zone
* Vehicle moved at abnormal speed
* Activity occurred during midnight
* Excessive repeated trips detected

---

# Advantages

* Real-time surveillance
* Automated monitoring
* Reduced manual inspection
* Faster suspicious activity detection
* Scalable smart mining solution
* Cloud-based officer notifications
* User-friendly monitoring interface

---

# Future Enhancements

* IoT GPS device integration
* Live vehicle tracking using ESP32
* Cloud database integration
* Driver authentication system
* Geofencing implementation
* Mobile application support
* CCTV integration
* Deep learning-based predictive analysis

---

# Installation

## Clone Repository

```bash
git clone https://github.com/Sathish120804/Dig_safe_tracker_dashboard.git
```

---

# Install Dependencies

```bash
pip install pandas scikit-learn streamlit folium streamlit-folium requests
```

---

# Run Application

```bash
streamlit run app.py
```

---

# Project Output

The system provides:

* AI-generated suspicious activity alerts
* Real-time GPS monitoring dashboard
* Live mining zone visualization
* Officer notification system
* Interactive analytics dashboard

---

# Conclusion

DigSafe Tracker demonstrates how Artificial Intelligence and GPS telemetry can be used to build smart surveillance systems for preventing illegal mining activities.

The system intelligently analyzes mining vehicle behavior and automatically identifies suspicious activities using anomaly detection techniques.

By integrating AI monitoring, live visualization, and automated alerts, the project provides an efficient and scalable solution for modern mining surveillance systems.

---

# Developed By

## Sathish A

Electronics and Communication Engineering
Government College of Engineering

---

# Repository

[DigSafe Tracker GitHub Repository](https://github.com/Sathish120804/Dig_safe_tracker_dashboard?utm_source=chatgpt.com)
