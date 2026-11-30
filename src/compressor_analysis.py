
# First Industrial AI Project
# Compressor Energy Performance Analysis

from statistics import median

# 1. Create sample industrial measurements

readings = [
    {
        "period": "A",
        "running": True,
        "power_kw": 72,
        "airflow_nm3_h": 600,
        "pressure_bar": 7.0
    },
    {
        "period": "B",
        "running": True,
        "power_kw": 75,
        "airflow_nm3_h": 590,
        "pressure_bar": 7.0
    },
    {
        "period": "C",
        "running": True,
        "power_kw": 80,
        "airflow_nm3_h": 560,
        "pressure_bar": 7.0
    },
    {
        "period": "D",
        "running": False,
        "power_kw": 0,
        "airflow_nm3_h": 0,
        "pressure_bar": 0
    },
    {
        "period": "E",
        "running": False,
        "power_kw": 90,
        "airflow_nm3_h": 570,
        "pressure_bar": 7.0
        }

]


# 2. Calculate specific energy consumption

def calculate_sec(power_kw, airflow_nm3_h):

    if airflow_nm3_h <= 0:
        return None

    sec = power_kw / airflow_nm3_h

    return sec


# 3. Calculate SEC for each observation

for reading in readings:

    reading["sec"] = calculate_sec(
        reading["power_kw"],
        reading["airflow_nm3_h"]
    )


# 4. Establish an illustrative baseline

valid_sec = [
    reading["sec"]
    for reading in readings
    if reading["sec"] is not None
]

baseline = median(valid_sec)

# 5. Define an illustrative investigation threshold

threshold = baseline * 1.15


# 6. Display the results

print("COMPRESSOR PERFORMANCE ANALYSIS")
print("--------------------------------")

print(f"Median baseline SEC: {baseline:.3f}")
print(f"Investigation threshold: {threshold:.3f}")


for reading in readings:

    if reading["sec"] is None:

        status = "OFFLINE"
        sec_display = "N/A"

    elif reading["sec"] > threshold:

        status = "REVIEW REQUIRED"
        sec_display = f"{reading['sec']:.3f}"

    else:

        status = "WITHIN ILLUSTRATIVE BASELINE"
        sec_display = f"{reading['sec']:.3f}"

    print(
        f"{reading['period']} "
        f"{sec_display} "
        f"{status}"
    )

