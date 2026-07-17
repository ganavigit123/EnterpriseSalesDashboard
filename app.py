"""
Main Application Bootloader.
Loads initial data frames from the persistent layer and spins up the multi-threaded Dash server instance.
"""
import dash
import dash_bootstrap_components as dbc
import logging
from config import AppConfig
from dashboard.layout import build_dashboard_ui
from dashboard.callbacks import register_dashboard_callbacks
from utils.helpers import fetch_performance_cube_data, fetch_inventory_metrics

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)

# Initialize Dash application framework context
app = dash.Dash(
    __name__,
    external_stylesheets=[dbc.themes.BOOTSTRAP],
    title="Enterprise Analytics Center",
    suppress_callback_exceptions=True
)
server = app.server

def bootloader():
    logger.info("Initializing Enterprise Analytics Center Core Bootloader Sequences...")
    
    # Ingest persistent operational data sets into high-performance system memory cache
    sales_df = fetch_performance_cube_data()
    inventory_df = fetch_inventory_metrics()
    
    if sales_df.empty:
        logger.warning("Sales matrix cache returned empty state. Please verify seed engine population states.")
        
    # Render UI layout
    app.layout = build_dashboard_ui(sales_df)
    
    # Wire reactive events to callback loop
    register_dashboard_callbacks(sales_df, inventory_df)
    
    logger.info("System fully booted. Ready to handle client transaction streams.")

bootloader()

if __name__ == "__main__":
    app.run(host=AppConfig.HOST, port=AppConfig.PORT, debug=AppConfig.DEBUG)