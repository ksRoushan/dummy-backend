
from sqlalchemy import Column, Integer, String
from app.models.base import Base
class DimProduct(Base):
    __tablename__ = "dim_product"
    id = Column(Integer, primary_key=True)
    material_id = Column(String, unique=True)
    product_line = Column(String)
