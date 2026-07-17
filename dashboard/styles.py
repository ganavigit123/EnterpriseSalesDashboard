"""
Design Framework Theme Definition Asset.
Stores atomic styling variables for both Dark and Light dashboard modes.
"""
# Shared Style Blueprints
CARD_STYLE_LIGHT = {
    "borderRadius": "12px",
    "boxShadow": "0 4px 6px -1px rgba(0,0,0,0.05), 0 2px 4px -1px rgba(0,0,0,0.03)",
    "backgroundColor": "#FFFFFF",
    "border": "1px solid #E2E8F0",
    "padding": "20px",
    "transition": "all 0.3s cubic-bezier(.25,.8,.25,1)"
}

CARD_STYLE_DARK = {
    "borderRadius": "12px",
    "boxShadow": "0 4px 6px -1px rgba(0,0,0,0.2)",
    "backgroundColor": "#1E293B",
    "border": "1px solid #334155",
    "padding": "20px",
    "transition": "all 0.3s cubic-bezier(.25,.8,.25,1)"
}

SIDEBAR_STYLE_LIGHT = {
    "backgroundColor": "#F1F5F9",
    "padding": "24px",
    "borderRight": "1px solid #E2E8F0",
    "height": "100%"
}

SIDEBAR_STYLE_DARK = {
    "backgroundColor": "#0F172A",
    "padding": "24px",
    "borderRight": "1px solid #1E293B",
    "height": "100%"
}