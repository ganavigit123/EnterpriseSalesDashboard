"""
Multi-Tiered Dropdown Control Grid.
Creates responsive control inputs to handle real-time slice-and-dice data filtering.
"""
from dash import dcc, html
import dash_bootstrap_components as dbc
import pandas as pd

def render_control_filter_panel(df: pd.DataFrame) -> html.Div:
    regions = sorted(df['region'].unique()) if 'region' in df.columns else []
    categories = sorted(df['category'].unique()) if 'category' in df.columns else []
    brands = sorted(df['brand'].unique()) if 'brand' in df.columns else []
    
    return html.Div([
        html.H5("Control Matrix Filters", className="mb-4 text-secondary font-weight-bold"),
        
        html.Label("Operational Territory Region", className="small font-weight-bold text-muted"),
        dcc.Dropdown(
            id="filter-region",
            options=[{"label": r, "value": r} for r in regions],
            multi=True,
            placeholder="Select Regions...",
            className="mb-3"
        ),
        
        html.Label("Product Inventory Category", className="small font-weight-bold text-muted"),
        dcc.Dropdown(
            id="filter-category",
            options=[{"label": c, "value": c} for c in categories],
            multi=True,
            placeholder="Select Categories...",
            className="mb-3"
        ),
        
        html.Label("Corporate Brand Domain", className="small font-weight-bold text-muted"),
        dcc.Dropdown(
            id="filter-brand",
            options=[{"label": b, "value": b} for b in brands],
            multi=True,
            placeholder="Select Brands...",
            className="mb-4"
        ),
        
        dbc.Button("Reset Operational Filters", id="btn-reset-filters", color="danger", outline=True, size="sm", className="w-100 mb-2"),
        dbc.Button("Export Reporting Package (XLSX)", id="btn-export-excel", color="success", size="sm", className="w-100")
    ])