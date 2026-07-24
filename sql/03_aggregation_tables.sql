-- Daily Family Sales

CREATE TABLE daily_family_sales AS
SELECT
    s.date,
    i.family,
    SUM(s.unit_sales) AS total_sales
FROM sales s
JOIN items i
ON s.item_nbr = i.item_nbr
GROUP BY
    s.date,
    i.family;

-------------------------------------------------

-- Daily Store Sales

CREATE TABLE daily_store_sales AS
SELECT
    date,
    store_nbr,
    SUM(unit_sales) AS total_sales
FROM sales
GROUP BY
    date,
    store_nbr;

-------------------------------------------------

-- Monthly Family Sales

CREATE TABLE monthly_family_sales AS
SELECT
    DATE_TRUNC('month', s.date) AS month,
    i.family,
    SUM(s.unit_sales) AS total_sales
FROM sales s
JOIN items i
ON s.item_nbr = i.item_nbr
GROUP BY
    month,
    i.family;

-------------------------------------------------

-- Monthly Store Sales

CREATE TABLE monthly_store_sales AS
SELECT
    DATE_TRUNC('month', date) AS month,
    store_nbr,
    SUM(unit_sales) AS total_sales
FROM sales
GROUP BY
    month,
    store_nbr;