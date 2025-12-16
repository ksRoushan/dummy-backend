
from sqlalchemy import Column, Integer, String
from app.models.base import Base
class DimCountry(Base):
    __tablename__ = "dim_country"
    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True)
