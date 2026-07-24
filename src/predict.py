from feature_engineering import prepare_data

import joblib

import pandas as pd

# =====================================
# LOAD DATA
# =====================================

X_train, X_test, y_train, y_test = prepare_data()

# =====================================
# LOAD TRAINED MODEL
# =====================================

print("\nLoading trained model...\n")

model = joblib.load(
    "models/gradient_boosting.pkl"
)

print("Model Loaded Successfully!\n")

# =====================================
# MAKE PREDICTIONS
# =====================================

predictions = model.predict(X_test)

predictions = predictions.clip(min=0)

# =====================================
# RESULTS
# =====================================

results = pd.DataFrame({

    "Actual Demand": y_test.values,

    "Predicted Demand": predictions

})

print(results.head(20))

print("\n")

print(results.describe())