"""
KPI Component Render Pipeline.
Generates structured stat components with responsive grid alignment.
"""
from dash import html
import dash_bootstrap_components as dbc
from .styles import CARD_STYLE_LIGHT, CARD_STYLE_DARK

def create_kpi_card(title: str, value: str, subtitle: str, dark_mode: bool = False) -> dbc.Card:
    current_style = CARD_STYLE_DARK if dark_mode else CARD_STYLE_LIGHT
    text_color = "#F1F5F9" if dark_mode else "#0F172A"
    sub_color = "#94A3B8" if dark_mode else "#64748B"
    
    return dbc.Card(
        dbc.CardBody([
            html.H6(title, className="text-uppercase tracking-wider font-weight-bold mb-2", style={"color": sub_color, "fontSize": "0.75rem"}),
            html.H3(value, className="font-weight-bold mb-1", style={"color": text_color, "fontFamily": "Inter, sans-serif"}),
            html.P(subtitle, className="mb-0 small", style={"color": sub_color})
        ]),
        style=current_style,
        className="mb-4 shadow-hover"
    )