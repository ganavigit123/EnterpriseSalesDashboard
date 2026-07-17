"""
Enterprise Analytical Visual Engine.
Builds and renders the full suite of 20 distinct corporate charts using Plotly.
"""
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from config import DashboardTheme

def _apply_theme_fallback(fig, dark_mode: bool):
    theme = "plotly_dark" if dark_mode else "plotly_white"
    bg_color = DashboardTheme.CARD_BG_DARK if dark_mode else DashboardTheme.CARD_BG_LIGHT
    text_color = DashboardTheme.TEXT_PRIMARY_DARK if dark_mode else DashboardTheme.TEXT_PRIMARY_LIGHT
    
    fig.update_layout(
        template=theme,
        paper_bgcolor=bg_color,
        plot_bgcolor=bg_color,
        font=dict(color=text_color, family="Inter, sans-serif"),
        margin=dict(l=40, r=40, t=40, b=40),
        hovermode="closest"
    )

# 1. India Map Pipeline
def render_india_choropleth(df: pd.DataFrame, dark_mode: bool) -> go.Figure:
    state_data = df.groupby('state')['salesamount'].sum().reset_index()
    # Mocking structural scatter geocode mapping as standard enterprise fallback
    fig = px.scatter_geo(
        state_data,
        locations="state",
        locationmode="country names",
        size="salesamount",
        projection="natural earth",
        title="Territorial Revenue Densities",
        color_discrete_sequence=[DashboardTheme.COLOR_PRIMARY]
    )
    _apply_theme_fallback(fig, dark_mode)
    return fig

# 2. Weekly Sales Trend
def render_weekly_trend(df: pd.DataFrame, dark_mode: bool) -> go.Figure:
    weekly = df.groupby('week')['salesamount'].sum().reset_index()
    fig = px.line(weekly, x='week', y='salesamount', title="Weekly Core Run Rate Tracking", markers=True,
                  color_discrete_sequence=[DashboardTheme.COLOR_PRIMARY])
    _apply_theme_fallback(fig, dark_mode)
    return fig

# 3. Monthly Sales Trend
def render_monthly_trend(df: pd.DataFrame, dark_mode: bool) -> go.Figure:
    monthly = df.groupby('month')['salesamount'].sum().reset_index()
    fig = px.bar(monthly, x='month', y='salesamount', title="Monthly Consolidated Sales Pipeline",
                 color_discrete_sequence=[DashboardTheme.COLOR_SECONDARY])
    _apply_theme_fallback(fig, dark_mode)
    return fig

# 4. Promotion Highlight Line Chart
def render_promo_highlight(df: pd.DataFrame, dark_mode: bool) -> go.Figure:
    promo_timeline = df.groupby(['month', 'promotionname'])['salesamount'].sum().reset_index()
    fig = px.line(promo_timeline, x='month', y='salesamount', color='promotionname', title="Campaign Trajectory Lifecycles",
                  color_discrete_sequence=DashboardTheme.CATEGORICAL_SCALE)
    _apply_theme_fallback(fig, dark_mode)
    return fig

# 5. Promotion Effectiveness Bar
def render_promo_effectiveness(df: pd.DataFrame, dark_mode: bool) -> go.Figure:
    eff = df.groupby('promotiontype')['salesamount'].mean().reset_index()
    fig = px.bar(eff, x='promotiontype', y='salesamount', title="Average Yield by Campaign Mechanism",
                 color='salesamount', color_continuous_scale=px.colors.sequential.Viridis)
    _apply_theme_fallback(fig, dark_mode)
    return fig

# 6. Sales by Category
def render_sales_by_category(df: pd.DataFrame, dark_mode: bool) -> go.Figure:
    cat = df.groupby('category')['salesamount'].sum().reset_index()
    fig = px.pie(cat, values='salesamount', names='category', title="Category Matrix Share",
                 color_discrete_sequence=DashboardTheme.CATEGORICAL_SCALE, hole=0.4)
    _apply_theme_fallback(fig, dark_mode)
    return fig

# 7. Sales by Brand
def render_sales_by_brand(df: pd.DataFrame, dark_mode: bool) -> go.Figure:
    brand = df.groupby('brand')['salesamount'].sum().reset_index().sort_values(by='salesamount', ascending=False).head(10)
    fig = px.bar(brand, x='salesamount', y='brand', orientation='h', title="Top 10 Performing Brand Portfolios",
                 color_discrete_sequence=[DashboardTheme.COLOR_NEUTRAL])
    _apply_theme_fallback(fig, dark_mode)
    return fig

# 8. Top 10 Products
def render_top_products(df: pd.DataFrame, dark_mode: bool) -> go.Figure:
    prod = df.groupby('productname')['salesamount'].sum().reset_index().sort_values(by='salesamount', ascending=False).head(10)
    fig = px.bar(prod, x='salesamount', y='productname', orientation='h', title="Top 10 Standard SKUs",
                 color_discrete_sequence=[DashboardTheme.COLOR_ACCENT])
    _apply_theme_fallback(fig, dark_mode)
    return fig

# 9. Top 10 Stores
def render_top_stores(df: pd.DataFrame, dark_mode: bool) -> go.Figure:
    st = df.groupby('storename')['salesamount'].sum().reset_index().sort_values(by='salesamount', ascending=False).head(10)
    fig = px.bar(st, x='storename', y='salesamount', title="Top 10 Retail Footprints",
                 color_discrete_sequence=[DashboardTheme.COLOR_PRIMARY])
    _apply_theme_fallback(fig, dark_mode)
    return fig

# 10. Top Regions
def render_top_regions(df: pd.DataFrame, dark_mode: bool) -> go.Figure:
    reg = df.groupby('region')['salesamount'].sum().reset_index()
    fig = px.pie(reg, values='salesamount', names='region', title="Regional Revenue Splits",
                 color_discrete_sequence=DashboardTheme.CATEGORICAL_SCALE)
    _apply_theme_fallback(fig, dark_mode)
    return fig

# 11. Inventory Before vs After Promotion
def render_inv_before_after(df: pd.DataFrame, dark_mode: bool) -> go.Figure:
    promo_inv = df[df['promotionid'] != 0].groupby('promotionname')[['inventorybefore', 'inventoryafter']].mean().reset_index().head(10)
    fig = go.Figure()
    fig.add_trace(go.Bar(x=promo_inv['promotionname'], y=promo_inv['inventorybefore'], name='Pre-Campaign Stock', marker_color=DashboardTheme.COLOR_PRIMARY))
    fig.add_trace(go.Bar(x=promo_inv['promotionname'], y=promo_inv['inventoryafter'], name='Post-Campaign Stock', marker_color=DashboardTheme.COLOR_DANGER))
    fig.update_layout(title="Average Stock Depletion Dynamics", barmode='group')
    _apply_theme_fallback(fig, dark_mode)
    return fig

# 12. Inventory vs Sales Scatter Plot
def render_inv_vs_sales_scatter(df: pd.DataFrame, dark_mode: bool) -> go.Figure:
    fig = px.scatter(df.sample(1000), x='inventorybefore', y='salesamount', color='category',
                     title="Stock Buffer vs Transaction Value Dispersion", opacity=0.6,
                     color_discrete_sequence=DashboardTheme.CATEGORICAL_SCALE)
    _apply_theme_fallback(fig, dark_mode)
    return fig

# 13. Revenue by Region (Bar Variant)
def render_revenue_by_region_bar(df: pd.DataFrame, dark_mode: bool) -> go.Figure:
    reg = df.groupby('region')['salesamount'].sum().reset_index()
    fig = px.bar(reg, x='region', y='salesamount', title="Territorial Allocation Benchmarks",
                 color_discrete_sequence=[DashboardTheme.COLOR_SECONDARY])
    _apply_theme_fallback(fig, dark_mode)
    return fig

# 14. Revenue by Zone
def render_revenue_by_zone(df: pd.DataFrame, dark_mode: bool) -> go.Figure:
    zone = df.groupby('zone')['salesamount'].sum().reset_index()
    fig = px.bar(zone, x='zone', y='salesamount', title="Zonal Sub-Market Yields",
                 color_discrete_sequence=[DashboardTheme.COLOR_NEUTRAL])
    _apply_theme_fallback(fig, dark_mode)
    return fig

# 15. Sales Heatmap (Day vs Category)
def render_sales_heatmap(df: pd.DataFrame, dark_mode: bool) -> go.Figure:
    pivot = df.pivot_table(index='category', columns='month', values='salesamount', aggfunc='sum').fillna(0)
    fig = px.imshow(pivot, labels=dict(x="Operating Month", y="Inventory Category", color="Gross Revenue"),
                    title="Product Class Temporal Density Matrix", color_continuous_scale="Viridis")
    _apply_theme_fallback(fig, dark_mode)
    return fig

# 16. Sales Distribution Histogram
def render_sales_distribution(df: pd.DataFrame, dark_mode: bool) -> go.Figure:
    fig = px.histogram(df, x='salesamount', nbins=50, title="Order Ticket Distribution Value Frequency",
                       color_discrete_sequence=[DashboardTheme.COLOR_PRIMARY])
    _apply_theme_fallback(fig, dark_mode)
    return fig

# 17. Discount Analysis
def render_discount_analysis(df: pd.DataFrame, dark_mode: bool) -> go.Figure:
    disc = df.groupby('category')['discount'].mean().reset_index()
    fig = px.bar(disc, x='category', y='discount', title="Average Promotional Markdown Policy by Category",
                 color_discrete_sequence=[DashboardTheme.COLOR_DANGER])
    _apply_theme_fallback(fig, dark_mode)
    return fig

# 18. Revenue TreeMap
def render_revenue_treemap(df: pd.DataFrame, dark_mode: bool) -> go.Figure:
    fig = px.treemap(df, path=['region', 'category', 'brand'], values='salesamount',
                     title="Structural Composition Breakdown Hierarchies",
                     color_discrete_sequence=DashboardTheme.CATEGORICAL_SCALE)
    _apply_theme_fallback(fig, dark_mode)
    return fig

# 19. Category Sunburst Chart
def render_category_sunburst(df: pd.DataFrame, dark_mode: bool) -> go.Figure:
    sub_df = df.groupby(['category', 'brand'])['salesamount'].sum().reset_index()
    fig = px.sunburst(sub_df, path=['category', 'brand'], values='salesamount',
                      title="Proportional Product Group Distributions",
                      color_discrete_sequence=DashboardTheme.CATEGORICAL_SCALE)
    _apply_theme_fallback(fig, dark_mode)
    return fig

# 20. Waterfall Chart showing Revenue Contribution
def render_waterfall_contribution(df: pd.DataFrame, dark_mode: bool) -> go.Figure:
    cat_rev = df.groupby('category')['salesamount'].sum().reset_index()
    categories = cat_rev['category'].tolist()
    amounts = cat_rev['salesamount'].tolist()
    
    fig = go.Figure(go.Waterfall(
        name="Revenue Growth Matrix", orientation="v",
        measure=["relative"] * len(categories),
        x=categories,
        textposition="outside",
        text=[f"₹{x/1e6:.1f}M" for x in amounts],
        y=amounts,
        connector={"line":{"color":"rgb(63, 63, 63)"}},
    ))
    fig.update_layout(title="Waterfall Revenue Stream Contributions")
    _apply_theme_fallback(fig, dark_mode)
    return fig