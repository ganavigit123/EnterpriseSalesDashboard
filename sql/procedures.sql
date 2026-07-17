-- Analytical Core Logic Stored Procedures (PostgreSQL Syntax Engine)

-- Procedure to compute exact incremental baseline sales and lift figures per promotion
CREATE OR REPLACE PROCEDURE calculate_promotion_lift_metrics()
LANGUAGE plpgsql
AS $$
BEGIN
    DROP TABLE IF EXISTS temp_promotion_lift_results;
    
    CREATE TABLE temp_promotion_lift_results AS
    WITH BaselineSales AS (
        -- Calculate typical average sales performance when no promotion runs (PromoID = 0)
        SELECT 
            ProductID,
            StoreID,
            AVG(SalesAmount) as AvgBaselineDailyRevenue,
            AVG(Quantity) as AvgBaselineDailyUnits
        FROM Sales
        WHERE PromotionID = 0
        GROUP BY ProductID, StoreID
    ),
    PromoSales AS (
        -- Calculate typical performance during active execution windows
        SELECT 
            s.PromotionID,
            s.ProductID,
            s.StoreID,
            SUM(s.SalesAmount) as ActivePromoRevenue,
            SUM(s.Quantity) as ActivePromoUnits,
            COUNT(DISTINCT s.Date) as ActiveDays
        FROM Sales s
        WHERE s.PromotionID <> 0
        GROUP BY s.PromotionID, s.ProductID, s.StoreID
    )
    SELECT 
        ps.PromotionID,
        ps.ProductID,
        ps.StoreID,
        ps.ActivePromoRevenue,
        (COALESCE(bs.AvgBaselineDailyRevenue, 0) * ps.ActiveDays) as ExpectedBaselineRevenue,
        CASE 
            WHEN (COALESCE(bs.AvgBaselineDailyRevenue, 0) * ps.ActiveDays) = 0 THEN 0
            ELSE ((ps.ActivePromoRevenue - (COALESCE(bs.AvgBaselineDailyRevenue, 0) * ps.ActiveDays)) / (COALESCE(bs.AvgBaselineDailyRevenue, 0) * ps.ActiveDays)) * 100
        END as PromotionRevenueLiftPercent
    FROM PromoSales ps
    LEFT JOIN BaselineSales bs ON ps.ProductID = bs.ProductID AND ps.StoreID = bs.StoreID;
END;
$$;