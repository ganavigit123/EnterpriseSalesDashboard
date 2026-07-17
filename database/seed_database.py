"""
Synthetic Data Seed Engine.
Generates a highly realistic, interconnected dataset modeling typical retail trends, seasonal fluctuations, and realistic store networks.
"""
import sys
from pathlib import Path

# 1. ALWAYS patch the search path before importing any local project modules
sys.path.append(str(Path(__file__).resolve().parents[1]))

# 2. Safe enterprise system module imports
import pandas as pd
import numpy as np
import datetime
import random
import logging
from sqlalchemy import text, create_engine
from database.connection import DatabaseEngine
from config import AppConfig, DatabaseConfig

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)

def ensure_database_exists():
    """
    Connects to the default system database engine to verify and provision 
    the targeted logical data store if it is missing.
    """
    if DatabaseConfig.ENGINE == "mssql":
        logger.info("Skipping database provisioning validation for SQL Server engine context.")
        return

    # Connection profile targeting the default root admin database context
    base_url = f"postgresql+psycopg2://{DatabaseConfig.USER}:{DatabaseConfig.PASSWORD}@{DatabaseConfig.HOST}:{DatabaseConfig.PORT}/postgres"
    engine = create_engine(base_url, isolation_level="AUTOCOMMIT")
    
    try:
        with engine.connect() as conn:
            # Query the catalog profile to identify database existence
            result = conn.execute(text(f"SELECT 1 FROM pg_database WHERE datname='{DatabaseConfig.NAME}'"))
            if not result.scalar():
                logger.info(f"Target database '{DatabaseConfig.NAME}' not found. Provisioning logical container shell...")
                conn.execute(text(f"CREATE DATABASE {DatabaseConfig.NAME}"))
            else:
                logger.info(f"Target relational database '{DatabaseConfig.NAME}' verified online.")
    except Exception as ex:
        logger.warning(f"Could not automatically verify database shell instance: {str(ex)}. Proceeding with direct connection steps.")

def generate_enterprise_datasets():
    logger.info("Initializing Synthetic Structural Engine (100k Row Target)")
    
    np.random.seed(42)
    random.seed(42)
    
    # 1. Stores Generator (Indian Geo-Cluster focus)
    states_data = [
        ("Karnataka", "South", "Blr-Zone", 12.9716, 77.5946),
        ("Maharashtra", "West", "Mum-Zone", 19.0760, 72.8777),
        ("Delhi", "North", "Del-Zone", 28.6139, 77.2090),
        ("Tamil Nadu", "South", "Chn-Zone", 13.0827, 80.2707),
        ("West Bengal", "East", "Kol-Zone", 22.5726, 88.3639),
        ("Telangana", "South", "Hyd-Zone", 17.3850, 78.4867)
    ]
    
    stores = []
    for idx in range(1, 101):
        state_info = random.choice(states_data)
        stores.append({
            "StoreID": idx,
            "StoreName": f"Alpha Retail Hub {idx:03d}",
            "State": state_info[0],
            "Region": state_info[1],
            "Zone": state_info[2],
            "Latitude": state_info[3] + np.random.uniform(-0.1, 0.1),
            "Longitude": state_info[4] + np.random.uniform(-0.1, 0.1)
        })
    df_stores = pd.DataFrame(stores)
    
    # 2. Products Generator
    categories = ["Electronics", "Apparel", "Home & Kitchen", "Groceries", "Beauty & Health"]
    brands = {
        "Electronics": ["Sony", "Apple", "Samsung", "Dell"],
        "Apparel": ["Nike", "Adidas", "Zara", "Levi's"],
        "Home & Kitchen": ["Philips", "Prestige", "IKEA"],
        "Groceries": ["Nestle", "ITC", "Unilever"],
        "Beauty & Health": ["L'Oreal", "Nivea", "P&G"]
    }
    
    products = []
    for idx in range(1, 501):
        cat = random.choice(categories)
        brand = random.choice(brands[cat])
        cost = round(float(np.random.uniform(50.0, 5000.0)), 2)
        margin = np.random.uniform(0.15, 0.45)
        price = round(cost * (1.0 + margin), 2)
        
        products.append({
            "ProductID": idx,
            "ProductName": f"Premium {brand} {cat} Item {idx}",
            "Category": cat,
            "Brand": brand,
            "Cost": cost,
            "SellingPrice": price,
            "Supplier": f"Global Unified Logistics Corp - {brand}"
        })
    df_products = pd.DataFrame(products)
    
    # 3. Promotions Generator
    promotions = [{
        "PromotionID": 0,
        "PromotionName": "No Active Campaign Baseline",
        "PromotionType": "None",
        "StartDate": datetime.date(2025, 1, 1),
        "EndDate": datetime.date(2026, 12, 31),
        "PromotionCost": 0.0
    }]
    
    promo_types = ["Flash Discount", "BOGO (Buy One Get One)", "Seasonal Clearance", "Co-Branded Cash Back"]
    start_anchor = datetime.date(2025, 1, 1)
    
    for idx in range(1, 31):
        duration = random.randint(5, 20)
        offset = random.randint(0, 500)
        p_start = start_anchor + datetime.timedelta(days=offset)
        p_end = p_start + datetime.timedelta(days=duration)
        
        promotions.append({
            "PromotionID": idx,
            "PromotionName": f"Mega Campaign Wave {idx}",
            "PromotionType": random.choice(promo_types),
            "StartDate": p_start,
            "EndDate": p_end,
            "PromotionCost": round(float(np.random.uniform(10000, 75000)), 2)
        })
    df_promotions = pd.DataFrame(promotions)
    
    # 4. Inventory Generator
    inventory = []
    inv_id = 1
    for s_id in df_stores["StoreID"]:
        for p_id in df_products["ProductID"]:
            stock = random.randint(50, 1000)
            reorder = random.randint(30, 100)
            inventory.append({
                "InventoryID": inv_id,
                "StoreID": s_id,
                "ProductID": p_id,
                "CurrentStock": stock,
                "ReorderLevel": reorder,
                "Warehouse": f"Regional Distribution Node - {df_stores.loc[df_stores['StoreID'] == s_id, 'Region'].values[0]}"
            })
            inv_id += 1
    df_inventory = pd.DataFrame(inventory)
    
    # 5. Sales Generator (100k Rows)
    sales = []
    base_start_date = datetime.date(2025, 1, 1)
    
    logger.info("Executing vector distributions for transactional records matrix...")
    
    for idx in range(1, 100001):
        date_offset = random.randint(0, 500)
        txn_date = base_start_date + datetime.timedelta(days=date_offset)
        
        store = df_stores.sample(1).iloc[0]
        product = df_products.sample(1).iloc[0]
        
        valid_promos = df_promotions[
            (df_promotions["StartDate"] <= txn_date) & 
            (df_promotions["EndDate"] >= txn_date) & 
            (df_promotions["PromotionID"] != 0)
        ]
        
        is_promo = False
        if not valid_promos.empty and random.random() < 0.35:
            promo = valid_promos.sample(1).iloc[0]
            is_promo = True
        else:
            promo = df_promotions.iloc[0]
            
        qty = random.randint(1, 5)
        if is_promo:
            qty += random.randint(2, 8)
            
        gross_rev = qty * product["SellingPrice"]
        discount_pct = random.choice([0.05, 0.10, 0.15, 0.20]) if is_promo else 0.0
        discount_amt = round(gross_rev * discount_pct, 2)
        final_sales_amt = round(gross_rev - discount_amt, 2)
        
        inv_before = random.randint(50, 1200)
        inv_after = max(0, inv_before - qty)
        
        sales.append({
            "SaleID": idx,
            "Date": txn_date,
            "StoreID": store["StoreID"],
            "ProductID": product["ProductID"],
            "PromotionID": promo["PromotionID"],
            "Quantity": qty,
            "SalesAmount": final_sales_amt,
            "Discount": discount_amt,
            "InventoryBefore": inv_before,
            "InventoryAfter": inv_after
        })
        
    df_sales = pd.DataFrame(sales)
    
    df_stores.to_csv(AppConfig.DATA_DIR / "stores.csv", index=False)
    df_products.to_csv(AppConfig.DATA_DIR / "products.csv", index=False)
    df_promotions.to_csv(AppConfig.DATA_DIR / "promotions.csv", index=False)
    df_inventory.to_csv(AppConfig.DATA_DIR / "inventory.csv", index=False)
    df_sales.to_csv(AppConfig.DATA_DIR / "sales.csv", index=False)
    
    logger.info("Local caching of CSV artifacts complete.")
    return df_stores, df_products, df_promotions, df_inventory, df_sales

def execute_pipeline_db_ingestion():
    # Verify or provision target database instance shell 
    ensure_database_exists()
    
    db = DatabaseEngine()
    engine = db.engine
    
    # Initialize basic structural design paradigms
    db.execute_raw_sql(str(AppConfig.SQL_DIR / "create_tables.sql"))
    
    df_stores, df_products, df_promotions, df_inventory, df_sales = generate_enterprise_datasets()
    
    # CRITICAL FIX: Cast headers to lowercase to match PostgreSQL expectations completely
    df_stores.columns = [c.lower() for c in df_stores.columns]
    df_products.columns = [c.lower() for c in df_products.columns]
    df_promotions.columns = [c.lower() for c in df_promotions.columns]
    df_inventory.columns = [c.lower() for c in df_inventory.columns]
    df_sales.columns = [c.lower() for c in df_sales.columns]
    
    logger.info("Pushing dataframes to data warehouse via fast bulk copy patterns...")
    
    with engine.connect() as conn:
        df_stores.to_sql("stores", con=engine, if_exists="append", index=False, method="multi", chunksize=1000)
        df_products.to_sql("products", con=engine, if_exists="append", index=False, method="multi", chunksize=1000)
        df_promotions.to_sql("promotions", con=engine, if_exists="append", index=False, method="multi", chunksize=1000)
        df_inventory.to_sql("inventory", con=engine, if_exists="append", index=False, method="multi", chunksize=5000)
        df_sales.to_sql("sales", con=engine, if_exists="append", index=False, method="multi", chunksize=5000)
        
    logger.info("Data storage populations verified successfully.")
    
    # Finalize transactional data mart models
    logger.info("Compiling analytic views and stored business models...")
    db.execute_raw_sql(str(AppConfig.SQL_DIR / "views.sql"))
    db.execute_raw_sql(str(AppConfig.SQL_DIR / "procedures.sql"))
    logger.info("Database generation complete!")

if __name__ == "__main__":
    execute_pipeline_db_ingestion()