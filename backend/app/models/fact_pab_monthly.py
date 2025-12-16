
from sqlalchemy import Column, Integer, Date, Numeric, ForeignKey
from app.models.base import Base
class FactPABMonthly(Base):
    __tablename__ = "fact_pab_monthly"
    country_id = Column(Integer, ForeignKey("dim_country.id"), primary_key=True)
    product_id = Column(Integer, ForeignKey("dim_product.id"), primary_key=True)
    month = Column(Date, primary_key=True)
    lp_qty = Column(Numeric)
    inventory_qty = Column(Numeric)
    open_po_qty = Column(Numeric)
    receipts_qty = Column(Numeric)
    pab = Column(Numeric)
    fc_with_po = Column(Numeric)
    fc_without_po = Column(Numeric)
