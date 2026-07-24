from database_connection import get_dataframe
from urllib.parse import quote_plus
import pandas as pd
from sklearn.preprocessing import LabelEncoder


query = """
SELECT *
FROM forecasting_dataset_final
"""

df = get_dataframe(query)

print(df.head())
print(df.info())

print(df.isnull().sum())

df = df.dropna(
    subset=[
        "lag_1",
        "lag_7",
        "lag_30",
        "rolling_avg_7",
        "rolling_avg_30"
    ]
)

df["holiday_type"] = df["holiday_type"].fillna("No Holiday")

df["oil_price"] = df["oil_price"].ffill()

df["oil_price"] = df["oil_price"].bfill()

family_encoder = LabelEncoder()
holiday_encoder = LabelEncoder()

df["family"] = family_encoder.fit_transform(df["family"])

df["holiday_type"] = holiday_encoder.fit_transform(df["holiday_type"])

print(df.info())
print(df.isnull().sum())
print(df.head())

# Convert date to datetime
df["date"] = pd.to_datetime(df["date"])

# Sort by date
df = df.sort_values("date")

# Create train-test split
split_date = "2017-01-01"

train = df[df["date"] < split_date]
test = df[df["date"] >= split_date]

X_train = train.drop(columns=["date", "total_sales"])
y_train = train["total_sales"]

X_test = test.drop(columns=["date", "total_sales"])
y_test = test["total_sales"]

print("\nTraining Shape:", X_train.shape)
print("Testing Shape :", X_test.shape)

def prepare_data():
    return X_train, X_test, y_train, y_test, train, test

def get_reporting_data():
    """
    Returns the cleaned dataframe used for reporting.
    This dataframe keeps business columns that are useful
    for dashboards but are not used for ML training.
    """

    return df.copy()