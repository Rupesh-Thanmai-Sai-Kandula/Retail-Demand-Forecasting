# 📊 Retail Demand Forecasting & Inventory Optimization

An end-to-end Data Science project that predicts retail product demand and generates inventory recommendations using PostgreSQL, Python, Machine Learning, and Power BI.


# 🚀 Project Overview

Retail businesses generate massive amounts of transactional data every day. Accurately forecasting demand helps businesses reduce stockouts, avoid overstocking, and optimize inventory levels.

This project builds a complete demand forecasting pipeline starting from raw retail data stored in PostgreSQL to business-ready insights presented in a Power BI dashboard.

The project includes:

- PostgreSQL Database Design
- Advanced SQL Analytics
- Feature Engineering
- Machine Learning Forecasting
- Inventory Optimization
- Interactive Power BI Dashboard


# 🏗 Project Architecture

```text
Raw Retail Dataset (10 GB)

        │
        ▼

PostgreSQL Database
(125+ Million Rows)

        │
        ▼

Advanced SQL
(Window Functions, Aggregations, Indexing)

        │
        ▼

Feature Engineering

        │
        ▼

Machine Learning
(Gradient Boosting Regressor)

        │
        ▼

Model Persistence (.pkl)

        │
        ▼

Demand Prediction

        │
        ▼

Inventory Optimization

        │
        ▼

Power BI Executive Dashboard
```


# 📂 Project Structure

```text
Retail-Demand-Forecasting/

├── app/
├── dashboard/
├── data/
│   ├── raw/
│   └── inventory_recommendations.csv
│
├── docs/
├── models/
│   ├── gradient_boosting.pkl
│   ├── family_encoder.pkl
│   └── holiday_encoder.pkl
│
├── notebooks/
├── screenshots/
│   └── dashboard.png
│
├── sql/
├── src/
│   ├── config.py
│   ├── database_connection.py
│   ├── feature_engineering.py
│   ├── forecasting_experiment.py
│   ├── model_comparison.py
│   ├── train_model.py
│   ├── predict.py
│   └── inventory_optimizer.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

# 🗄 Database

Database:

**PostgreSQL 18**

Major Tables:

- Sales
- Stores
- Items
- Holidays
- Oil Prices
- Transactions

Aggregated Tables:

- Daily Sales Summary
- Daily Store Sales
- Daily Transactions
- Daily Family Sales
- Monthly Store Sales
- Monthly Family Sales
- Promotion Summary
- Store Performance


# 🛠 Technologies Used

# 📊 Dataset

- Dataset Size: ~10 GB
- Total Records Processed: 125+ Million
- Domain: Retail Sales Forecasting
- Database: PostgreSQL

### Programming

- Python

### Database

- PostgreSQL 18
- SQLAlchemy
- psycopg2

### Data Processing

- Pandas
- NumPy

### Machine Learning

- Scikit-Learn
- Gradient Boosting Regressor
- Random Forest
- Linear Regression

### Visualization

- Power BI

### Version Control

- Git
- GitHub


# 🤖 Machine Learning Pipeline

The forecasting model was built using multiple regression algorithms.

Models evaluated:

- Linear Regression
- Random Forest Regressor
- Gradient Boosting Regressor

After comparison, **Gradient Boosting Regressor** produced the best overall forecasting performance.

Evaluation Metrics:

- MAE (Mean Absolute Error)
- RMSE (Root Mean Squared Error)
- R² Score

The trained model is saved using **Joblib** for efficient inference without retraining.


# 📈 Feature Engineering

The following features were created:

- Lag Features (1, 7, 30 days)
- Rolling Average (7 days)
- Rolling Average (30 days)
- Day of Week
- Week of Year
- Month
- Year
- Holiday Information
- Oil Prices


# 📦 Inventory Optimization

The project converts demand forecasts into inventory recommendations.

Calculated Metrics:

- Current Stock
- Safety Stock
- Reorder Point
- Suggested Order Quantity
- Reorder Status

This enables business users to make inventory decisions based on forecasted demand.


# 📊 Power BI Dashboard

The executive dashboard includes:

- Total Sales
- Forecasted Demand
- Suggested Orders
- Products Requiring Reorder
- Average Daily Sales
- Sales Trend
- Forecast vs Actual Demand
- Top Product Families
- Reorder Status
- Holiday Impact
- Monthly Sales Distribution


# 🖼 Dashboard Preview

![Dashboard](screenshots/dashboard.png)


# ⚙ Installation

1. Clone the repository

```bash
git clone https://github.com/Rupesh-Thanmai-Sai-Kandula/Retail-Demand-Forecasting.git
```

2. Move into the project

```bash
cd Retail-Demand-Forecasting
```

3. Create and activate a virtual environment

```bash
python -m venv venv

venv\Scripts\activate
```

4. Install the required packages

```bash
pip install -r requirements.txt
```


# 👨‍💻 Author

**Rupesh Kandula**

Aspiring Data Scientist | Python | PostgreSQL | Machine Learning | Power BI

Email: Rupeshkandula12@gmail.com

GitHub:
https://github.com/Rupesh-Thanmai-Sai-Kandula

LinkedIn:
(https://www.linkedin.com/in/rupesh-thanmai-sai-kandula-a01452288/)
