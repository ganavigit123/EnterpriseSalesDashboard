-- Production Relational Schema Definition
-- Supports both PostgreSQL and Microsoft SQL Server standard data types

-- Drop constraints and tables if existing to guarantee clean re-runs
DROP TABLE IF EXISTS Sales;
DROP TABLE IF EXISTS Inventory;
DROP TABLE IF EXISTS Promotions;
DROP TABLE IF EXISTS Stores;
DROP TABLE IF EXISTS Products;

-- 1. Products Master Table
CREATE TABLE Products (
    ProductID INT PRIMARY KEY,
    ProductName VARCHAR(150) NOT NULL,
    Category VARCHAR(100) NOT NULL,
    Brand VARCHAR(100) NOT NULL,
    Cost DECIMAL(18, 2) NOT NULL CHECK (Cost >= 0),
    SellingPrice DECIMAL(18, 2) NOT NULL CHECK (SellingPrice >= 0),
    Supplier VARCHAR(150) NOT NULL
);

-- 2. Stores Master Table
CREATE TABLE Stores (
    StoreID INT PRIMARY KEY,
    StoreName VARCHAR(150) NOT NULL,
    State VARCHAR(100) NOT NULL,
    Region VARCHAR(50) NOT NULL,
    Zone VARCHAR(50) NOT NULL,
    Latitude DECIMAL(9, 6) NOT NULL,
    Longitude DECIMAL(9, 6) NOT NULL
);

-- 3. Promotions Master Table
CREATE TABLE Promotions (
    PromotionID INT PRIMARY KEY,
    PromotionName VARCHAR(150) NOT NULL,
    PromotionType VARCHAR(100) NOT NULL,
    StartDate DATE NOT NULL,
    EndDate DATE NOT NULL,
    PromotionCost DECIMAL(18, 2) NOT NULL CHECK (PromotionCost >= 0),
    CONSTRAINT chk_promo_dates CHECK (EndDate >= StartDate)
);

-- 4. Inventory Analytical Matrix Table
CREATE TABLE Inventory (
    InventoryID INT PRIMARY KEY,
    StoreID INT NOT NULL,
    ProductID INT NOT NULL,
    CurrentStock INT NOT NULL CHECK (CurrentStock >= 0),
    ReorderLevel INT NOT NULL CHECK (ReorderLevel >= 0),
    Warehouse VARCHAR(150) NOT NULL,
    FOREIGN KEY (StoreID) REFERENCES Stores(StoreID),
    FOREIGN KEY (ProductID) REFERENCES Products(ProductID)
);

-- 5. Sales Transaction Ledger Table
CREATE TABLE Sales (
    SaleID BIGINT PRIMARY KEY,
    Date DATE NOT NULL,
    StoreID INT NOT NULL,
    ProductID INT NOT NULL,
    PromotionID INT NOT NULL,
    Quantity INT NOT NULL CHECK (Quantity > 0),
    SalesAmount DECIMAL(18, 2) NOT NULL CHECK (SalesAmount >= 0),
    Discount DECIMAL(18, 2) NOT NULL DEFAULT 0.00 CHECK (Discount >= 0),
    InventoryBefore INT NOT NULL CHECK (InventoryBefore >= 0),
    InventoryAfter INT NOT NULL CHECK (InventoryAfter >= 0),
    FOREIGN KEY (StoreID) REFERENCES Stores(StoreID),
    FOREIGN KEY (ProductID) REFERENCES Products(ProductID),
    FOREIGN KEY (PromotionID) REFERENCES Promotions(PromotionID)
);

-- Create enterprise indexing strategy for optimized multi-dimensional filter performance
CREATE INDEX idx_sales_date ON Sales(Date);
CREATE INDEX idx_sales_store ON Sales(StoreID);
CREATE INDEX idx_sales_product ON Sales(ProductID);
CREATE INDEX idx_sales_promotion ON Sales(PromotionID);
CREATE INDEX idx_products_cat_brand ON Products(Category, Brand);
CREATE INDEX idx_stores_geo ON Stores(Region, State, Zone);
CREATE INDEX idx_inventory_lookup ON Inventory(StoreID, ProductID);