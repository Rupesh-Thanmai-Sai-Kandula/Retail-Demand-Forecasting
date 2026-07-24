-- Top Selling Product Families

SELECT
    family,
    SUM(total_sales) AS sales
FROM daily_family_sales
GROUP BY family
ORDER BY sales DESC;

-------------------------------------------------

-- Monthly Sales

SELECT
    month,
    SUM(total_sales)
FROM monthly_family_sales
GROUP BY month
ORDER BY month;

-------------------------------------------------

-- Best Performing Stores

SELECT
    store_nbr,
    SUM(total_sales) AS sales
FROM daily_store_sales
GROUP BY store_nbr
ORDER BY sales DESC;

-------------------------------------------------

-- Holiday Impact

SELECT
    h.holiday_type,
    AVG(f.total_sales)
FROM daily_family_sales f
LEFT JOIN holidays h
ON f.date = h.date
GROUP BY h.holiday_type;

-------------------------------------------------

-- Promotion Performance

SELECT
    AVG(onpromotion::INT) AS promotion_rate,
    SUM(unit_sales)
FROM sales;

-------------------------------------------------

-- Average Daily Sales by Family

SELECT
    family,
    AVG(total_sales)
FROM daily_family_sales
GROUP BY family
ORDER BY AVG(total_sales) DESC;