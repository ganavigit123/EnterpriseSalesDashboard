"""
Dynamic Database Ingestion Layer.
Pipes active data frames from internal memory caches or operational views.
"""
import pandas as pd
import logging
from database.connection import DatabaseEngine

logger = logging.getLogger(__name__)

def fetch_performance_cube_data() -> pd.DataFrame:
    db = DatabaseEngine()
    query = "SELECT * FROM vw_sales_performance_cube;"
    try:
        df = pd.read_sql(query, con=db.engine)
        # Standardize labels to clean lowercase
        df.columns = [c.lower() for c in df.columns]
        return df
    except Exception as ex:
        logger.error(f"Failed to fetch performance cube data: {str(ex)}")
        return pd.DataFrame()

def fetch_inventory_metrics() -> pd.DataFrame:
    db = DatabaseEngine()
    query = "SELECT * FROM inventory;"
    try:
        df = pd.read_sql(query, con=db.engine)
        df.columns = [c.lower() for c in df.columns]
        return df
    except Exception as ex:
        logger.error(f"Failed to fetch inventory metrics: {str(ex)}")
        return pd.DataFrame()