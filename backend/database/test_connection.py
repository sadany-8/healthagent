from backend.database.connection import SessionLocal, engine
from backend.app.utils.logging import logger
from sqlalchemy import text

def test_db_connection():
    try:
        logger.info("Testing database connection...")

        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            logger.info(f"Database responded with: {result.scalar()}")

        session = SessionLocal()
        session.execute(text("SELECT 1"))
        session.close()

        logger.info("Database connection successful ✅")
        return True

    except Exception as e:
        logger.error(f"Database connection failed ❌: {e}")
        return False

test_db_connection()

