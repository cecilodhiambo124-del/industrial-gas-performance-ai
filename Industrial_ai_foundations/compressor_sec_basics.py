readings = [
    {
        "equipment": "C-101",
        "energy_kwh": 18.0,
        "gas_volume_nm3": 150.0,
        "running": True
    },
    {
        "equipment": "C-102",
        "energy_kwh": 19.05,
        "gas_volume_nm3": 150.0,
        "running": True
    },
    {
        "equipment": "C-103",
        "energy_kwh": 21.45,
        "gas_volume_nm3": 150.0,
        "running": True
    },
    {
        "equipment": "C-104",
        "energy_kwh": 0.0,
        "gas_volume_nm3": 0.0,
        "running": False
    },
    {
        "equipment": "C-105",
        "energy_kwh": 23.70,
        "gas_volume_nm3": 150.0,
        "running": True
    },
    {
        "equipment": "C-106",
        "energy_kwh": 20,
        "gas_volume_nm3": 150.0,
        "running": True
    },
    {
        "equipment": "C-107",
        "energy_kwh": 10,
        "gas_volume_nm3": 0,
        "running": True
    }
]

# 1. Defining the sec calculation function

def calculate_sec(reading):

    if not reading["running"]:
        return None

    if reading["gas_volume_nm3"] <= 0:
        return None

    sec = (
        reading["energy_kwh"]
        / reading["gas_volume_nm3"]
    )

    return sec

# 2. Initializing an empty list

sec_values = []

# 3. Processing all the compressor readings

for reading in readings:

    sec = calculate_sec(reading)

    if sec is None:

        if not reading["running"]:
            print(
                f"{reading['equipment']}: OFFLINE"
            )
        else:
            print(
                f"{reading['equipment']}: INVALID GAS VOLUME"
            )

    else:

        sec_values.append(sec)

        print(
            f"{reading['equipment']}: "
            f"{sec:.3f} kWh/Nm3"
        )

# 4. Calculating the average sec

if len(sec_values) > 0:

    baseline_sec = (
        sum(sec_values) / len(sec_values)
    )

    print("\nCOMPRESSOR PERFORMANCE SUMMARY")

    print(
        f"Average SEC: {baseline_sec:.3f} kWh/Nm3"
    )

else:

    print("No valid compressor measurements available.")


