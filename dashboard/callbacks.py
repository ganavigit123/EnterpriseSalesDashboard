"""
Central State Router and Reactive Pipeline Engine.
Intercepts UI events, applies high-performance vector filtration slices, and hot-swaps all 20 charts simultaneously.
Safe-wrapped automated insights layout using markdown support.
"""
import io
import pandas as pd
from dash import Input, Output, State, callback, dcc, html
import dash_bootstrap_components as dbc
from .cards import create_kpi_card
from . import charts
from utils.calculations import calculate_promotion_lift, calculate_inventory_turnover, extract_automated_insights

def register_dashboard_callbacks(core_sales_df: pd.DataFrame, inventory_df: pd.DataFrame):
    
    @callback(
        [
            Output("automated-insights-banner", "children"),
            Output("kpi-metrics-ribbon", "children"),
            Output("chart-india-map", "figure"),
            Output("chart-weekly-trend", "figure"),
            Output("chart-monthly-trend", "figure"),
            Output("chart-promo-highlight", "figure"),
            Output("chart-promo-eff", "figure"),
            Output("chart-sales-cat", "figure"),
            Output("chart-sales-brand", "figure"),
            Output("chart-top-products", "figure"),
            Output("chart-top-stores", "figure"),
            Output("chart-top-regions", "figure"),
            Output("chart-inv-before-after", "figure"),
            Output("chart-inv-scatter", "figure"),
            Output("chart-rev-region-bar", "figure"),
            Output("chart-rev-zone", "figure"),
            Output("chart-sales-heatmap", "figure"),
            Output("chart-sales-dist", "figure"),
            Output("chart-discount-analysis", "figure"),
            Output("chart-treemap", "figure"),
            Output("chart-cat-sunburst", "figure"),
            Output("chart-waterfall", "figure")
        ],
        [
            Input("filter-region", "value"),
            Input("filter-category", "value"),
            Input("filter-brand", "value"),
            Input("theme-state-store", "data"),
            Input("auto-refresh-timer", "n_intervals")
        ]
    )
    def operational_pipeline_router(regions, categories, brands, theme_data, n_intervals):
        dark_mode = theme_data.get('dark_mode', False)
        
        # Apply strict memory-isolated DataFrame filtration slices
        sliced_df = core_sales_df.copy()
        if regions:
            sliced_df = sliced_df[sliced_df['region'].isin(regions)]
        if categories:
            sliced_df = sliced_df[sliced_df['category'].isin(categories)]
        if brands:
            sliced_df = sliced_df[sliced_df['brand'].isin(brands)]
            
        # 1. Compute Pipeline Business KPIs
        total_rev = sliced_df['salesamount'].sum() if not sliced_df.empty else 0.0
        total_units = int(sliced_df['quantity'].sum()) if not sliced_df.empty else 0
        promo_lift = calculate_promotion_lift(sliced_df)
        
        avg_inv = 0.0
        if not inventory_df.empty and 'currentstock' in inventory_df.columns:
            avg_inv = inventory_df['currentstock'].mean()
        inv_turnover = calculate_inventory_turnover(total_units, avg_inv)
        
        # 2. Extract Automated System Insights
        insights = extract_automated_insights(sliced_df, inventory_df)
        
        # FIX: Encapsulate string inside a Markdown block to avoid Dash rendering schema errors
        insight_markdown = dcc.Markdown(
            f"⚡ **Executive Analytics Core Summary:** Highest performing Category is **{insights.get('best_category')}** "
            f"driven by brand group **{insights.get('best_brand')}**. "
            f"Operational Risk Assessment flags **{insights.get('inventory_risk_count')} SKUs running below safety reorder limits**.",
            style={"margin": "0", "padding": "5px"}
        )
        
        # 3. Assemble Core KPI Ribbon Elements
        kpi_layout = [
            dbc.Col(create_kpi_card("Consolidated Value Stream", f"₹{total_rev:,.2f}", "Total Gross Financial Revenue", dark_mode), md=3),
            dbc.Col(create_kpi_card("Volume Throughput", f"{total_units:,} Units", "Total Volume Sold Across Stores", dark_mode), md=3),
            dbc.Col(create_kpi_card("Campaign Value Lift", f"{promo_lift:.2f}%", "Incremental Margin Performance", dark_mode), md=3),
            dbc.Col(create_kpi_card("Stock Cleared Index", f"{inv_turnover:.2f}x", "Inventory Velocity Metric", dark_mode), md=3)
        ]
        
        # 4. Generate the full 20-Chart Visual Fleet
        return (
            insight_markdown,
            kpi_layout,
            charts.render_india_choropleth(sliced_df, dark_mode),
            charts.render_weekly_trend(sliced_df, dark_mode),
            charts.render_monthly_trend(sliced_df, dark_mode),
            charts.render_promo_highlight(sliced_df, dark_mode),
            charts.render_promo_effectiveness(sliced_df, dark_mode),
            charts.render_sales_by_category(sliced_df, dark_mode),
            charts.render_sales_by_brand(sliced_df, dark_mode),
            charts.render_top_products(sliced_df, dark_mode),
            charts.render_top_stores(sliced_df, dark_mode),
            charts.render_top_regions(sliced_df, dark_mode),
            charts.render_inv_before_after(sliced_df, dark_mode),
            charts.render_inv_vs_sales_scatter(sliced_df, dark_mode),
            charts.render_revenue_by_region_bar(sliced_df, dark_mode),
            charts.render_revenue_by_zone(sliced_df, dark_mode),
            charts.render_sales_heatmap(sliced_df, dark_mode),
            charts.render_sales_distribution(sliced_df, dark_mode),
            charts.render_discount_analysis(sliced_df, dark_mode),
            charts.render_revenue_treemap(sliced_df, dark_mode),
            charts.render_category_sunburst(sliced_df, dark_mode),
            charts.render_waterfall_contribution(sliced_df, dark_mode)
        )

    # Reset Filter Button Functionality
    @callback(
        [Output("filter-region", "value"),
         Output("filter-category", "value"),
         Output("filter-brand", "value")],
        [Input("btn-reset-filters", "n_clicks")],
        prevent_initial_call=True
    )
    def clear_filter_selections(n_clicks):
        return None, None, None

    # Excel Export Data Pipeline
    @callback(
        Output("download-excel-io", "data"),
        Input("btn-export-excel", "n_clicks"),
        prevent_initial_call=True
    )
    def generate_excel_download_package(n_clicks):
        output = io.BytesIO()
        with pd.ExcelWriter(output, engine='openpyxl') as writer:
            core_sales_df.head(5000).to_excel(writer, sheet_name="Sales Stream Slices", index=False)
            inventory_df.head(5000).to_excel(writer, sheet_name="Inventory Metrics", index=False)
        return dcc.send_bytes(output.getvalue(), "Enterprise_Analytics_Package.xlsx")

    # Dark Theme Toggle
    @callback(
        Output("theme-state-store", "data"),
        Input("btn-theme-toggle", "n_clicks"),
        State("theme-state-store", "data"),
        prevent_initial_call=True
    )
    def toggle_dashboard_theme(n_clicks, current_theme):
        return {'dark_mode': not current_theme.get('dark_mode', False)}