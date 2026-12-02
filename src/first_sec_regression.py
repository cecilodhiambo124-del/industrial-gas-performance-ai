from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

readings = [
    {"pressure": 6.0, "temperature": 20, "sec": 0.130},
    {"pressure": 6.0, "temperature": 23, "sec": 0.129},
    {"pressure": 6.0, "temperature": 26, "sec": 0.132},
    {"pressure": 6.0, "temperature": 29, "sec": 0.129},
    {"pressure": 6.0, "temperature": 32, "sec": 0.132},

    {"pressure": 6.5, "temperature": 20, "sec": 0.131},
    {"pressure": 6.5, "temperature": 23, "sec": 0.135},
    {"pressure": 6.5, "temperature": 26, "sec": 0.133},
    {"pressure": 6.5, "temperature": 29, "sec": 0.136},
    {"pressure": 6.5, "temperature": 32, "sec": 0.133},

    {"pressure": 7.0, "temperature": 20, "sec": 0.138},
    {"pressure": 7.0, "temperature": 23, "sec": 0.136},
    {"pressure": 7.0, "temperature": 26, "sec": 0.138},
    {"pressure": 7.0, "temperature": 29, "sec": 0.136},
    {"pressure": 7.0, "temperature": 32, "sec": 0.139},

    {"pressure": 7.5, "temperature": 20, "sec": 0.137},
    {"pressure": 7.5, "temperature": 23, "sec": 0.141},
    {"pressure": 7.5, "temperature": 26, "sec": 0.140},
    {"pressure": 7.5, "temperature": 29, "sec": 0.144},
    {"pressure": 7.5, "temperature": 32, "sec": 0.141},

    {"pressure": 8.0, "temperature": 20, "sec": 0.144},
    {"pressure": 8.0, "temperature": 23, "sec": 0.142},
    {"pressure": 8.0, "temperature": 26, "sec": 0.144},
    {"pressure": 8.0, "temperature": 29, "sec": 0.146},
    {"pressure": 8.0, "temperature": 32, "sec": 0.145}
]

X = []
y = []

for reading in readings:

    features = [
        reading["pressure"],
        reading["temperature"]
    ]

    X.append(features)

    y.append(reading["sec"])

print("Features:")
print(X)

print("\nTarget:")
print(y)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nDATASET SPLIT")

print("Training features:", len(X_train))
print("Testing features:", len(X_test))

print("Training targets:", len(y_train))
print("Testing targets:", len(y_test))

model = LinearRegression()

model.fit(X_train, y_train)

print("\nMODEL PARAMETERS")

print("Intercept:", model.intercept_)

print("Coefficients:", model.coef_)

predictions = model.predict(X_test)

print("\nMODEL PREDICTIONS")

for actual, predicted in zip(y_test, predictions):

    print(
        f"Actual SEC: {actual:.3f}, "
        f"Predicted SEC: {predicted:.3f}"
    )

mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print("\nMODEL PERFORMANCE")
print(f"Mean Absolute Error: {mae:.6f}")
print(f"R-squared: {r2:.4f}")
