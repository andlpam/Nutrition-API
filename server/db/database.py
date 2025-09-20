#Motor SQLAlchemy
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

from ..core import config
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession

settings = config.get_settings()

engine = create_engine(settings.DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class Base(DeclarativeBase):
    pass

def get_db():
    db = SessionLocal()
    try:
        yield db
    except Exception as e:
        print(f"An error occurred while accessing the database: {e}")
        db.rollback()
    finally:
        db.close()
