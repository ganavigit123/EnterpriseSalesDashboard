import sys
from pathlib import Path

# 1. ALWAYS fix the path first thing!
sys.path.append(str(Path(__file__).resolve().parents[1]))

# 2. Now you can safely import your custom root modules
import logging
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, scoped_session
from config import DatabaseConfig

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)

# ... the rest of your connection code stays the same

class DatabaseEngine:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(DatabaseEngine, cls).__new__(cls)
            connection_url = DatabaseConfig.get_connection_string()
            
            # Mask credentials for secure internal system logs
            logger.info("Initializing connection engine with target connection profile")
            
            try:
                cls._instance.engine = create_engine(
                    connection_url,
                    pool_size=20,
                    max_overflow=10,
                    pool_timeout=30,
                    pool_recycle=1800
                )
                cls._instance.SessionFactory = scoped_session(
                    sessionmaker(bind=cls._instance.engine, autocommit=False, autoflush=False)
                )
                logger.info("Connection engine pool deployed successfully")
            except Exception as ex:
                logger.error(f"Critical connection pool generation failure: {str(ex)}")
                raise ex
        return cls._instance

    def get_session(self):
        return self.SessionFactory()
        
    def execute_raw_sql(self, script_path: str):
        session = self.get_session()
        try:
            with open(script_path, 'r') as file:
                sql_script = file.read()
            with session.begin():
                # FIX: Wrap the raw string inside text()
                session.execute(text(sql_script))
            logger.info(f"Successfully executed script asset: {script_path}")
        except Exception as ex:
            logger.error(f"Failed to execute database script asset {script_path}: {str(ex)}")
            raise ex
        finally:
            session.close()