"""
Global Configuration Management Module.
Parses environment properties and provides a centralized schema for corporate color palettes.
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Base Path Resolution
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

class DatabaseConfig:
    ENGINE = os.getenv("DB_ENGINE", "postgresql").lower()
    HOST = os.getenv("DB_HOST", "localhost")
    PORT = os.getenv("DB_PORT", "5432")
    NAME = os.getenv("DB_NAME", "sales_analytics_db")
    USER = os.getenv("DB_USER", "postgres")
    PASSWORD = os.getenv("DB_PASSWORD", "")
    
    @classmethod
    def get_connection_string(cls) -> str:
        if cls.ENGINE == "mssql":
            return f"mssql+pyodbc://{cls.USER}:{cls.PASSWORD}@{cls.HOST}:{cls.PORT}/{cls.NAME}?driver=ODBC+Driver+17+for+SQL+Server"
        # Default to PostgreSQL
        return f"postgresql+psycopg2://{cls.USER}:{cls.PASSWORD}@{cls.HOST}:{cls.PORT}/{cls.NAME}"

class DashboardTheme:
    # Enterprise Dark Blue and Ice White Palette
    BACKGROUND_DARK = "#0F172A"
    BACKGROUND_LIGHT = "#F8FAFC"
    
    CARD_BG_DARK = "#1E293B"
    CARD_BG_LIGHT = "#FFFFFF"
    
    TEXT_PRIMARY_DARK = "#F1F5F9"
    TEXT_PRIMARY_LIGHT = "#0F172A"
    
    TEXT_MUTED_DARK = "#94A3B8"
    TEXT_MUTED_LIGHT = "#64748B"
    
    # Chart Semantics
    COLOR_PRIMARY = "#3B82F6"      # Cobalt Blue
    COLOR_SECONDARY = "#10B981"    # Emerald Green
    COLOR_ACCENT = "#F59E0B"       # Amber
    COLOR_DANGER = "#EF4444"       # Coral Red
    COLOR_NEUTRAL = "#6366F1"      # Indigo
    
    # Scale Arrays for Plotly Engine
    SEQUENTIAL_SCALE = ["#EFF6FF", "#DBEAFE", "#BFDBFE", "#93C5FD", "#60A5FA", "#3B82F6", "#2563EB", "#1D4ED8", "#1E40AF", "#1E3A8A"]
    CATEGORICAL_SCALE = ["#3B82F6", "#10B981", "#F59E0B", "#EF4444", "#6366F1", "#EC4899", "#14B8A6", "#8B5CF6"]

class AppConfig:
    HOST = os.getenv("APP_HOST", "0.0.0.0")
    PORT = int(os.getenv("APP_PORT", 8050))
    DEBUG = os.getenv("DEBUG_MODE", "True").lower() == "true"
    DATA_DIR = BASE_DIR / "data"
    SQL_DIR = BASE_DIR / "sql"
    
    @classmethod
    def initialize_directories(cls):
        cls.DATA_DIR.mkdir(exist_ok=True)
        cls.SQL_DIR.mkdir(exist_ok=True)

AppConfig.initialize_directories()