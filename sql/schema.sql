-- Sales Data Analysis Dashboard: schema
-- Target: PostgreSQL / SQL Server / MySQL (minor type tweaks may be needed per engine)

DROP TABLE IF EXISTS sales_transactions;

CREATE TABLE sales_transactions (
    OrderID      INT PRIMARY KEY,
    OrderDate    DATE NOT NULL,
    Region       VARCHAR(50) NOT NULL,
    SalesRep     VARCHAR(100) NOT NULL,
    Product      VARCHAR(100) NOT NULL,
    Category     VARCHAR(50) NOT NULL,
    Quantity     INT NOT NULL,
    UnitPrice    DECIMAL(10,2) NOT NULL,
    DiscountPct  DECIMAL(4,2) NOT NULL,
    Revenue      DECIMAL(12,2) NOT NULL,
    Cost         DECIMAL(12,2) NOT NULL,
    Profit       DECIMAL(12,2) NOT NULL
);

CREATE INDEX idx_sales_date   ON sales_transactions (OrderDate);
CREATE INDEX idx_sales_region ON sales_transactions (Region);
CREATE INDEX idx_sales_cat    ON sales_transactions (Category);

-- Load with (Postgres example):
-- \copy sales_transactions FROM 'data/sales_data.csv' WITH (FORMAT csv, HEADER true);
