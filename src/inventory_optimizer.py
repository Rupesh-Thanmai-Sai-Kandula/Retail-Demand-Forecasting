from feature_engineering import prepare_data

import pandas as pd
import joblib
from joblib import load

# ==========================================
# LOAD PREPARED DATA
# ==========================================

X_train, X_test, y_train, y_test, train, test = prepare_data()

print("\nLoading trained model...\n")

# ==========================================
# LOAD TRAINED MODEL
# ==========================================

model = joblib.load(
    "models/gradient_boosting.pkl"
)

print("Model Loaded Successfully!")

# ==========================================
# MAKE PREDICTIONS
# ==========================================

predictions = model.predict(X_test)

# Remove negative predictions
predictions = predictions.clip(min=0)

# ==========================================
# CREATE RESULTS DATAFRAME
# ==========================================

results = X_test.copy()

results["Actual Demand"] = y_test.values
results["Predicted Demand"] = predictions

# ==========================================
# DECODE PRODUCT FAMILY
# ==========================================

family_encoder = load("models/family_encoder.pkl")

results["Family"] = family_encoder.inverse_transform(
    results["family"].astype(int)
)

# ==========================================
# ADD DATE
# ==========================================

results["Date"] = test["date"].values

# ==========================================
# RENAME COLUMNS
# ==========================================

results.rename(
    columns={
        "oil_price": "Oil Price",
        "holiday_type": "Holiday Type",
        "is_holiday": "Is Holiday",
        "day_of_week": "Day Of Week",
        "week_of_year": "Week Of Year",
        "month": "Month",
        "year": "Year",
        "rolling_avg_7": "Rolling Avg 7",
        "rolling_avg_30": "Rolling Avg 30"
    },
    inplace=True
)

# ==========================================
# INVENTORY CALCULATIONS
# ==========================================

SERVICE_LEVEL = 1.65
LEAD_TIME = 7

results["Current Stock"] = (
    results["Actual Demand"] * 0.80
).round()

results["Demand Std Dev"] = (
    results["Predicted Demand"] * 0.15
)

results["Safety Stock"] = (
    SERVICE_LEVEL
    * results["Demand Std Dev"]
    * (LEAD_TIME ** 0.5)
).round()

results["Reorder Point"] = (
    results["Predicted Demand"]
    + results["Safety Stock"]
).round()

results["Reorder Needed"] = (
    results["Current Stock"]
    < results["Reorder Point"]
)

results["Suggested Order"] = (
    results["Reorder Point"]
    - results["Current Stock"]
).clip(lower=0).round()

# ==========================================
# FINAL COLUMN ORDER
# ==========================================

results = results[
    [
        "Date",
        "Family",
        "Actual Demand",
        "Predicted Demand",
        "Current Stock",
        "Demand Std Dev",
        "Safety Stock",
        "Reorder Point",
        "Suggested Order",
        "Reorder Needed",
        "Is Holiday",
        "Holiday Type",
        "Oil Price",
        "Month",
        "Year",
        "Week Of Year",
        "Day Of Week"
    ]
]

# ==========================================
# DISPLAY RESULTS
# ==========================================

print("\n")
print("=" * 70)
print("INVENTORY OPTIMIZATION")
print("=" * 70)

print(results.head(20))

print("\n")
print(results.describe(include="all"))

# ==========================================
# EXPORT CSV
# ==========================================

results.to_csv(
    "data/inventory_recommendations.csv",
    index=False
)

print("\nInventory recommendations saved successfully!")
print("Location : data/inventory_recommendations.csv")