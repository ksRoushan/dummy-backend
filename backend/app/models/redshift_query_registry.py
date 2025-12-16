
from sqlalchemy import Column, Integer, String, Text, Boolean
from app.models.base import Base
class RedshiftQueryRegistry(Base):
    __tablename__ = "redshift_query_registry"
    id = Column(Integer, primary_key=True)
    query_name = Column(String, unique=True)
    query_sql = Column(Text)
    is_active = Column(Boolean, default=True)
