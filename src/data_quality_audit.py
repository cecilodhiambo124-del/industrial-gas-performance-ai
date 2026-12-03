import pandas as pd

readings = [
    {
        "timestamp": "2026-12-03 08:00",
        "pressure_bar": 6.5,
        "temperature_c": 24,
        "airflow_nm3_h": 150,
        "power_kw": 18.0
    },
    {
        "timestamp": "2026-12-03 08:05",
        "pressure_bar": 6.5,
        "temperature_c": 25,
        "airflow_nm3_h": 150,
        "power_kw": 18.3
    },
    {
        "timestamp": "2026-12-03 08:10",
        "pressure_bar": 7.0,
        "temperature_c": 26,
        "airflow_nm3_h": 150,
        "power_kw": 20.0
    },
    {
        "timestamp": "2026-12-03 08:15",
        "pressure_bar": None,
        "temperature_c": 27,
        "airflow_nm3_h": 150,
        "power_kw": 20.5
    },
    {
        "timestamp": "2026-12-03 08:20",
        "pressure_bar": 6.5,
        "temperature_c": 25,
        "airflow_nm3_h": 0,
        "power_kw": 18.0
    },
    {
        "timestamp": "2026-12-03 08:25",
        "pressure_bar": 9.5,
        "temperature_c": 28,
        "airflow_nm3_h": 150,
        "power_kw": 22.0
    },
    {
        "timestamp": "2026-12-03 08:30",
        "pressure_bar": 6.5,
        "temperature_c": 29,
        "airflow_nm3_h": -10,
        "power_kw": 18.5
    },
    {
        "timestamp": "2026-12-03 08:35",
        "pressure_bar": 6.5,
        "temperature_c": 30,
        "airflow_nm3_h": 150,
        "power_kw": 19.0
    },
    {
        "timestamp": "2026-12-03 08:35",
        "pressure_bar": 6.5,
        "temperature_c": 30,
        "airflow_nm3_h": 150,
        "power_kw": 19.0
    },
    {
        "timestamp": "2026-12-03 08:45",
        "pressure_bar": 6.5,
        "temperature_c": 32,
        "airflow_nm3_h": 150,
        "power_kw": 0
    }
]

df = pd.DataFrame(readings)

print("COMPRESSOR RAW DATA")
print(df.to_string(index=False))

print("\nDATASET INFORMATION")
print(df.info())

print("\nMISSING VALUES")
print(df.isna().sum())

print("\nDUPLICATE TIMESTAMPS")
print(df["timestamp"].duplicated().sum())

df["pressure_valid"] = (
    df["pressure_bar"].between(5.5, 8.5)
)

df["temperature_valid"] = (
    df["temperature_c"].between(10, 40)
)

df["airflow_valid"] = (
    df["airflow_nm3_h"] > 0
)

df["power_valid"] = (
    df["power_kw"] > 0
)

df["timestamp_duplicate"] = (
    df["timestamp"].duplicated(keep=False)
)

print("\nVALIDATION RESULTS")

columns = [
    "timestamp",
    "pressure_valid",
    "temperature_valid",
    "airflow_valid",
    "power_valid",
    "timestamp_duplicate"
]

print(df[columns].to_string(index=False))

def identify_quality_issues(row):

    issues = []

    if pd.isna(row["pressure_bar"]):
        issues.append("Missing pressure")

    elif not row["pressure_valid"]:
        issues.append("Pressure outside screening limits")

    if pd.isna(row["temperature_c"]):
        issues.append("Missing temperature")

    elif not row["temperature_valid"]:
        issues.append("Temperature outside screening limits")

    if pd.isna(row["airflow_nm3_h"]):
        issues.append("Missing airflow")

    elif row["airflow_nm3_h"] <= 0:
        issues.append("Zero or negative airflow")

    if pd.isna(row["power_kw"]):
        issues.append("Missing power")

    elif row["power_kw"] <= 0:
        issues.append("Zero or negative power")

    if row["timestamp_duplicate"]:
        issues.append("Duplicate timestamp")

    return issues


df["quality_issues"] = df.apply(
    identify_quality_issues,
    axis=1
)


def classify_issues(issues):

    if any(
        issue.startswith("Missing")
        or "Zero or negative" in issue
        for issue in issues
    ):
        return "INVALID"

    if len(issues) > 0:
        return "REVIEW"

    return "VALID"


df["quality_status"] = df["quality_issues"].apply(
    classify_issues
)

print("\nDETAILED DATA QUALITY REPORT")

print(
    df[
        ["timestamp", "quality_status", "quality_issues"]
    ].to_string(index=False)
)


df["sec_kwh_nm3"] = None

valid_mask = df["quality_status"] == "VALID"

df.loc[valid_mask, "sec_kwh_nm3"] = (
    df.loc[valid_mask, "power_kw"]
    / df.loc[valid_mask, "airflow_nm3_h"]
)

print("\nFINAL COMPRESSOR PERFORMANCE DATA")

print(
    df[
        [
            "timestamp",
            "quality_status",
            "sec_kwh_nm3"
        ]
    ].to_string(index=False)
)

df.to_csv("compressor_quality_report.csv", index=False)

print("\nQuality report exported successfully.")