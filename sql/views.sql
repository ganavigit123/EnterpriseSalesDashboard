-- ============================================================================
-- ENTERPRISE ANALYTICAL DATA MART VIEWS
-- Standardized for automated relational mapping and lightning-fast query execution.
-- ============================================================================

-- Force drop existing view dependencies to guarantee a clean system state
DROP VIEW IF EXISTS vw_inventory_turnover_analysis CASCADE;
DROP VIEW IF EXISTS vw_sales_performance_cube CASCADE;

-- ----------------------------------------------------------------------------
-- VIEW 1: Global Daily Core Transaction Flattened View (Performance Cube)
-- Combines time, geolocation, product segments, campaigns, and financial margins.
-- ----------------------------------------------------------------------------
CREATE OR REPLACE VIEW vw_sales_performance_cube AS
SELECT 
    s.saleid,
    s.date,
    EXTRACT(YEAR FROM s.date)::INT as year,
    EXTRACT(QUARTER FROM s.date)::INT as quarter,
    EXTRACT(MONTH FROM s.date)::INT as month,
    EXTRACT(WEEK FROM s.date)::INT as week,
    st.storeid,
    st.storename,
    st.state,
    st.region,
    st.zone,
    p.productid,
    p.productname,
    p.category,
    p.brand,
    p.cost,
    p.sellingprice,
    pr.promotionid,
    pr.promotionname,
    pr.promotiontype,
    s.quantity,
    s.salesamount,
    s.discount,
    (s.quantity * p.cost) as totalcost,
    (s.salesamount - (s.quantity * p.cost)) as grossmargin,
    s.inventorybefore,
    s.inventoryafter,
    (s.inventorybefore - s.inventoryafter) as stockreduction
FROM sales s
JOIN stores st ON s.storeid = st.storeid
JOIN products p ON s.productid = p.productid
JOIN promotions pr ON s.promotionid = pr.promotionid;

-- ----------------------------------------------------------------------------
-- VIEW 2: Product and Inventory Velocity Metrics
-- Tracks metrics like average stock counts, reorder status, and sell-through rates.
-- ----------------------------------------------------------------------------
CREATE OR REPLACE VIEW vw_inventory_turnover_analysis AS
SELECT 
    st.storeid,
    st.storename,
    p.productid,
    p.productname,
    p.category,
    COALESCE(SUM(s.quantity), 0) as totalunitssold,
    AVG(inv.currentstock) as averagestocklevel,
    inv.reorderlevel,
    CASE 
        WHEN AVG(inv.currentstock) = 0 THEN 0 
        ELSE ROUND((COALESCE(SUM(s.quantity), 0) / AVG(inv.currentstock))::NUMERIC, 4)
    END as inventoryturnoverrate
FROM inventory inv
JOIN stores st ON inv.storeid = st.storeid
JOIN products p ON inv.productid = p.productid
LEFT JOIN sales s ON s.storeid = inv.storeid AND s.productid = inv.productid
GROUP BY st.storeid, st.storename, p.productid, p.productname, p.category, inv.reorderlevel;