
# Industrial Gas Production Performance Intelligence

## 1. Project Overview

This project explores the application of data analytics and artificial intelligence to improve energy efficiency, equipment reliability, and operational performance in industrial gas production facilities.

The initial focus is compressor performance analysis, specifically investigating the relationship between electrical energy consumption, delivered airflow, and operating pressure.

The long-term objective is to develop an intelligent decision-support system that uses industrial operating data and machine learning to identify inefficiencies, detect abnormal operating patterns, and support process optimisation.

## 2. Business Problem

Industrial gas production facilities rely on energy-intensive equipment, particularly air compressors and Pressure Swing Adsorption (PSA) oxygen generation systems.

Inefficient compressor operation, variations in operating conditions, and equipment deterioration can increase electricity costs, reduce production efficiency, and contribute to unplanned downtime.

Conventional monitoring systems primarily rely on predefined operating thresholds and operator interpretation. Although useful, these approaches may not adequately capture complex relationships between equipment operating conditions and energy performance.

This project investigates how data analytics and machine learning can complement conventional industrial monitoring by identifying performance deviations and providing actionable operational insights.

## 3. Project Objectives

The project aims to:

- Analyse compressor energy consumption relative to delivered airflow.
- Establish engineering-based performance benchmarks.
- Investigate the relationship between operating pressure, electrical power, and airflow.
- Develop data-processing techniques for industrial sensor measurements.
- Apply machine learning to predict expected energy consumption.
- Investigate abnormal operating patterns and potential equipment deterioration.
- Explore intelligent approaches to industrial process optimisation.
- Develop a foundation for integrating AI-driven insights into industrial automation and monitoring systems.

## 4. Initial Input Variables

- Electrical input power (kW)
- Delivered airflow (Nm³/h)
- Discharge pressure (bar)
- Operating status

## 5. Future Input Variables

- Motor current
- Bearing temperature
- Vibration
- Compressor operating hours
- Start/stop frequency
- Ambient conditions
- Dryer dew point

## 6. Initial Output

- Specific energy consumption (kWh/Nm³)
- Investigation flag

## 7. Future Machine Learning Objectives

- Estimate expected energy consumption.
- Identify abnormal operating patterns.
- Investigate equipment-performance deterioration.
- Support maintenance and process decisions.

## 8. Expected Business Value

- Lower energy consumption per unit of production.
- Improved equipment reliability.
- Reduced unnecessary investigations.
- Better operational visibility.
- Improved operational decision-making through data-driven insights.

## 9. Research Limitations

Initial measurements are synthetic and illustrative.

No validated plant fault diagnosis or operational control capability is claimed.

Future model performance and business benefits will require validation using representative industrial data and appropriate engineering measurements.

## 10. Development Roadmap

The project will be developed progressively through the following stages:

1. Engineering-based compressor performance analysis.
2. Industrial data collection and preprocessing.
3. Exploratory data analysis and visualisation.
4. Classical machine learning for energy prediction.
5. Anomaly detection and equipment-performance monitoring.
6. Advanced modelling and intelligent process optimisation.
7. Model evaluation and deployment-oriented development.

## 11. Technology Stack

Planned technologies include:

- Python
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
- PyTorch
- Git and GitHub

Additional technologies will be introduced as the project develops.

## 12. Project Status

**Current stage:** Initial engineering analysis and Python foundations.

The project is under active development. Initial measurements are illustrative, and machine-learning capabilities have not yet been implemented.
