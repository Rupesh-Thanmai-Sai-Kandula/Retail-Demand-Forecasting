CREATE TABLE forecasting_features AS

SELECT

    dfs.date,

    dfs.family,

    dfs.total_sales,

    EXTRACT(DOW FROM dfs.date) AS day_of_week,

    EXTRACT(MONTH FROM dfs.date) AS month,

    EXTRACT(YEAR FROM dfs.date) AS year,

    EXTRACT(WEEK FROM dfs.date) AS week_of_year,

    LAG(total_sales,1)
    OVER(
        PARTITION BY family
        ORDER BY date
    ) AS lag_1,

    LAG(total_sales,7)
    OVER(
        PARTITION BY family
        ORDER BY date
    ) AS lag_7,

    LAG(total_sales,30)
    OVER(
        PARTITION BY family
        ORDER BY date
    ) AS lag_30,

    AVG(total_sales)
    OVER(
        PARTITION BY family
        ORDER BY date
        ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
    ) AS rolling_avg_7,

    AVG(total_sales)
    OVER(
        PARTITION BY family
        ORDER BY date
        ROWS BETWEEN 29 PRECEDING AND CURRENT ROW
    ) AS rolling_avg_30

FROM daily_family_sales dfs;