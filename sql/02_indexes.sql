CREATE INDEX idx_sales_date
ON sales(date);

CREATE INDEX idx_sales_store
ON sales(store_nbr);

CREATE INDEX idx_sales_item
ON sales(item_nbr);

CREATE INDEX idx_transactions_date
ON transactions(date);

CREATE INDEX idx_oil_date
ON oil_prices(date);

CREATE INDEX idx_holidays_date
ON holidays(date);

CREATE INDEX idx_items_family
ON items(family);