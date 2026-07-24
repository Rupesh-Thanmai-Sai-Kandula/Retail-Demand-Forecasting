from sqlalchemy import create_engine
from urllib.parse import quote_plus
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

password = quote_plus("Rupesh@12")

engine = create_engine(
    f"postgresql+psycopg2://postgres:{password}@localhost:5432/retail_demand_forecasting"
)

query = """
SELECT *
FROM forecasting_features_v3
"""

df = pd.read_sql(query, engine)

print(df.head())

print("\nShape:")
print(df.shape)

print("\nInfo:")
print(df.info())

print("\nNull Values:")
print(df.isnull().sum())

print("\nStatistics:")
print(df.describe())

df['date'] = pd.to_datetime(df['date'])
df = df.dropna()

print(df.isnull().sum())
print(df.shape)

le = LabelEncoder()
df['family'] = le.fit_transform(df['family'])

X = df.drop(
    columns=[
        'date',
        'total_sales'
    ]
)

y = df['total_sales']

df = df.sort_values('date')

split_date = '2017-01-01'

train = df[df['date'] < split_date]
test = df[df['date'] >= split_date]

X_train = train.drop(
    columns=['date', 'total_sales']
)

y_train = train['total_sales']

X_test = test.drop(
    columns=['date', 'total_sales']
)

y_test = test['total_sales']

print(X_train.shape)
print(X_test.shape)

model = RandomForestRegressor(
    n_estimators=200,
    random_state=42,
    n_jobs=-1
)

model.fit(
    X_train,
    y_train
)

y_pred = model.predict(X_test)

print(
    "MAE:",
    mean_absolute_error(
        y_test,
        y_pred
    )
)

print(
    "RMSE:",
    mean_squared_error(
        y_test,
        y_pred
    ) ** 0.5
)

print(
    "R2:",
    r2_score(
        y_test,
        y_pred
    )
)

feature_importance = pd.DataFrame({
    'Feature': X_train.columns,
    'Importance': model.feature_importances_
})

print(
    feature_importance
    .sort_values(
        by='Importance',
        ascending=False
    )
)