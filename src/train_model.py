from feature_engineering import prepare_data
import joblib
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

from feature_engineering import (
    prepare_data,
    family_encoder,
    holiday_encoder
)

import joblib
import os

# ==========================================
# LOAD DATA
# ==========================================

X_train, X_test, y_train, y_test = prepare_data()

# ==========================================
# CREATE MODEL
# ==========================================

model = GradientBoostingRegressor(
    random_state=42
)

# ==========================================
# TRAIN
# ==========================================

print("\nTraining model...\n")

model.fit(X_train, y_train)

# ==========================================
# EVALUATE
# ==========================================

predictions = model.predict(X_test)
predictions = predictions.clip(min=0)

mae = mean_absolute_error(y_test, predictions)
rmse = mean_squared_error(
    y_test,
    predictions
) ** 0.5

r2 = r2_score(
    y_test,
    predictions
)

print("=" * 60)
print("MODEL PERFORMANCE")
print("=" * 60)

print(f"MAE  : {mae:.2f}")
print(f"RMSE : {rmse:.2f}")
print(f"R²   : {r2:.4f}")

# ==========================================
# CREATE MODELS DIRECTORY
# ==========================================

os.makedirs("models", exist_ok=True)

# ==========================================
# SAVE MODEL
# ==========================================

joblib.dump(
    model,
    "models/gradient_boosting.pkl"
)

print("\nModel saved successfully!")

print("\nLocation:")

print("models/gradient_boosting.pkl")

joblib.dump(
    family_encoder,
    "models/family_encoder.pkl"
)

joblib.dump(
    holiday_encoder,
    "models/holiday_encoder.pkl"
)

print("\nEncoders saved successfully!")

print("family_encoder.pkl")
print("holiday_encoder.pkl")