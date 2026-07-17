-- Advanced Analytical Performance Queries for Multi-Dimensional Analysis

-- Query 1: Time Series Multi-Level Context Windowing (MoM and Cumulative Run Rates)
WITH MonthlyAggregates AS (
    SELECT 
        Year,
        Month,
        SUM(SalesAmount) as CurrentMonthRevenue,
        SUM(Quantity) as TotalUnits
    FROM vw_sales_performance_cube
    GROUP BY Year, Month
)
SELECT 
    Year,
    Month,
    CurrentMonthRevenue,
    LAG(CurrentMonthRevenue, 1) OVER (ORDER BY Year, Month) as PreviousMonthRevenue,
    ((CurrentMonthRevenue - LAG(CurrentMonthRevenue, 1) OVER (ORDER BY Year, Month)) / LAG(CurrentMonthRevenue, 1) OVER (ORDER BY Year, Month)) * 100 as MonthOverMonthGrowthPct,
    SUM(CurrentMonthRevenue) OVER (PARTITION BY Year ORDER BY Month) as YearToDateRevenue
FROM MonthlyAggregates
ORDER BY Year, Month;

-- Query 2: Product Performance Categorization via Window Functions
SELECT 
    Category,
    Brand,
    ProductName,
    SalesAmount,
    DENSE_RANK() OVER (PARTITION BY Category ORDER BY SalesAmount DESC) as InsideCategoryRank
FROM (
    SELECT 
        Category,
        Brand,
        ProductName,
        SUM(SalesAmount) as SalesAmount
    FROM vw_sales_performance_cube
    GROUP BY Category, Brand, ProductName
) Sub;