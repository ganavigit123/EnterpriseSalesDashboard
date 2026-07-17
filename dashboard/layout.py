"""
Global Presentation Interface Blueprint.
Assembles the complete dashboard template including the KPI ribbon, 20-chart layout framework, and side navigation.
"""
import pandas as pd
from dash import dcc, html
import dash_bootstrap_components as dbc
from .filters import render_control_filter_panel

def build_dashboard_ui(df: pd.DataFrame) -> dbc.Container:
    return dbc.Container([
        dcc.Store(id='theme-state-store', data={'dark_mode': False}),
        dcc.Download(id="download-excel-io"),
        
        # Upper Enterprise Header Row Navbar
        dbc.Row([
            dbc.Col(html.H2("Enterprise Sales & Promotion Engine", className="text-primary font-weight-bold"), md=8),
            dbc.Col([
                dbc.Button("Toggle Theme Profile", id="btn-theme-toggle", color="secondary", outline=True, size="sm", className="float-right mr-2"),
                dcc.Interval(id='auto-refresh-timer', interval=300000, n_intervals=0) # 5 Minute Auto-Refresh loop
            ], md=4, className="d-flex align-items-center justify-content-end")
        ], className="py-3 mb-4 border-bottom bg-white shadow-sm rounded"),
        
        # Lower Analytical Workstation Layout
        dbc.Row([
            # Control Dock Column
            dbc.Col([
                dbc.Card(dbc.CardBody(render_control_filter_panel(df)), className="p-2 shadow-sm border-0")
            ], md=3, className="mb-4"),
            
            # Content Presentation Panel
            dbc.Col([
                # Real-time Strategic Automated Insight Banner
                dbc.Alert(id="automated-insights-banner", color="info", className="mb-4 border-0 shadow-sm"),
                
                # Metric Summary Ribbon
                dbc.Row(id="kpi-metrics-ribbon", className="mb-2"),
                
                # Multi-Tab Chart Presentation Area
                dbc.Tabs([
                    dbc.Tab(label="Core Revenue Trends", children=[
                        dbc.Row([
                            dbc.Col(dcc.Graph(id="chart-india-map"), md=6, className="mt-4"),
                            dbc.Col(dcc.Graph(id="chart-weekly-trend"), md=6, className="mt-4"),
                        ]),
                        dbc.Row([
                            dbc.Col(dcc.Graph(id="chart-monthly-trend"), md=6, className="mt-4"),
                            dbc.Col(dcc.Graph(id="chart-sales-dist"), md=6, className="mt-4"),
                        ]),
                        dbc.Row([
                            dbc.Col(dcc.Graph(id="chart-waterfall"), md=12, className="mt-4")
                        ])
                    ]),
                    
                    dbc.Tab(label="Campaign Portfolio Effectiveness", children=[
                        dbc.Row([
                            dbc.Col(dcc.Graph(id="chart-promo-highlight"), md=6, className="mt-4"),
                            dbc.Col(dcc.Graph(id="chart-promo-eff"), md=6, className="mt-4"),
                        ]),
                        dbc.Row([
                            dbc.Col(dcc.Graph(id="chart-inv-before-after"), md=6, className="mt-4"),
                            dbc.Col(dcc.Graph(id="chart-discount-analysis"), md=6, className="mt-4"),
                        ])
                    ]),
                    
                    dbc.Tab(label="Inventory Matrix & Segment Densities", children=[
                        dbc.Row([
                            dbc.Col(dcc.Graph(id="chart-sales-cat"), md=6, className="mt-4"),
                            dbc.Col(dcc.Graph(id="chart-sales-brand"), md=6, className="mt-4"),
                        ]),
                        dbc.Row([
                            dbc.Col(dcc.Graph(id="chart-top-products"), md=6, className="mt-4"),
                            dbc.Col(dcc.Graph(id="chart-top-stores"), md=6, className="mt-4"),
                        ]),
                        dbc.Row([
                            dbc.Col(dcc.Graph(id="chart-inv-scatter"), md=6, className="mt-4"),
                            dbc.Col(dcc.Graph(id="chart-sales-heatmap"), md=6, className="mt-4"),
                        ])
                    ]),
                    
                    dbc.Tab(label="Structural Hierarchies & Geo Analysis", children=[
                        dbc.Row([
                            dbc.Col(dcc.Graph(id="chart-top-regions"), md=6, className="mt-4"),
                            dbc.Col(dcc.Graph(id="chart-rev-region-bar"), md=6, className="mt-4"),
                        ]),
                        dbc.Row([
                            dbc.Col(dcc.Graph(id="chart-rev-zone"), md=6, className="mt-4"),
                            dbc.Col(dcc.Graph(id="chart-cat-sunburst"), md=6, className="mt-4"),
                        ]),
                        dbc.Row([
                            dbc.Col(dcc.Graph(id="chart-treemap"), md=12, className="mt-4")
                        ])
                    ])
                ], className="nav-beautify")
            ], md=9)
        ])
    ], fluid=True, style={"backgroundColor": "#F8FAFC", "minHeight": "100vh"})