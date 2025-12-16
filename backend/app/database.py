
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import psycopg2
from app.config import settings
engine = create_engine(settings.POSTGRES_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)
def get_redshift_connection():
    return psycopg2.connect(**settings.REDSHIFT)
