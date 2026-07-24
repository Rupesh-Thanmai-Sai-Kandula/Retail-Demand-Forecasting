-- Create Database
CREATE DATABASE retail_demand_forecasting;

-- Connect to Database
\c retail_demand_forecasting;

-- Example Table Creation

CREATE TABLE sales (
    date DATE,
    store_nbr INT,
    item_nbr INT,
    unit_sales DOUBLE PRECISION,
    onpromotion BOOLEAN
);

CREATE TABLE items (
    item_nbr INT PRIMARY KEY,
    family VARCHAR(100)
);

CREATE TABLE stores (
    store_nbr INT PRIMARY KEY,
    city VARCHAR(100),
    state VARCHAR(100),
    type VARCHAR(10),
    cluster INT
);

CREATE TABLE holidays (
    date DATE,
    holiday_type VARCHAR(50),
    locale VARCHAR(50),
    locale_name VARCHAR(100),
    description TEXT,
    transferred BOOLEAN
);

CREATE TABLE oil_prices (
    date DATE,
    oil_price DOUBLE PRECISION
);

CREATE TABLE transactions (
    date DATE,
    store_nbr INT,
    transactions INT
);