
from sqlalchemy import Column, Integer, String, Numeric
from app.models.base import Base
class ConfigTargetCoverage(Base):
    __tablename__ = "config_target_coverage"
    id = Column(Integer, primary_key=True)
    product_line = Column(String, unique=True)
    target_months = Column(Numeric)
    buffer = Column(Numeric, default=0.5)
