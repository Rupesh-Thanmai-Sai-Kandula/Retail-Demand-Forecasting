from feature_engineering import prepare_data

X_train, X_test, y_train, y_test = prepare_data()

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.ensemble import GradientBoostingRegressor

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

import pandas as pd

def evaluate_model(model, model_name):

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    mae = mean_absolute_error(y_test, predictions)
    rmse = mean_squared_error(
        y_test,
        predictions
    ) ** 0.5

    r2 = r2_score(
        y_test,
        predictions
    )

    print("\n" + "="*60)
    print(model_name)
    print("="*60)

    print(f"MAE  : {mae:.2f}")
    print(f"RMSE : {rmse:.2f}")
    print(f"R²   : {r2:.4f}")

    return {
        "Model": model_name,
        "MAE": mae,
        "RMSE": rmse,
        "R2": r2
    }

linear_model = LinearRegression()

random_forest = RandomForestRegressor(
    n_estimators=200,
    random_state=42,
    n_jobs=-1
)

gradient_boost = GradientBoostingRegressor(
    random_state=42
)

results = []

results.append(
    evaluate_model(
        linear_model,
        "Linear Regression"
    )
)

results.append(
    evaluate_model(
        random_forest,
        "Random Forest"
    )
)

results.append(
    evaluate_model(
        gradient_boost,
        "Gradient Boosting"
    )
)

results_df = pd.DataFrame(results)

results_df = results_df.sort_values(
    by="R2",
    ascending=False
)

print("\n")
print("="*60)
print("MODEL COMPARISON")
print("="*60)

print(results_df)