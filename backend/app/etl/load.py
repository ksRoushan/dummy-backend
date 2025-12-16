
from app.database import SessionLocal
from app.models.fact_pab_monthly import FactPABMonthly
from app.models.dim_country import DimCountry
from app.models.dim_product import DimProduct
def load(rows):
    db = SessionLocal()
    for r in rows:
        c = db.query(DimCountry).filter_by(name=r["destination"]).first()
        if not c:
            c = DimCountry(name=r["destination"]); db.add(c); db.flush()
        p = db.query(DimProduct).filter_by(material_id=r["material_id"]).first()
        if not p:
            p = DimProduct(material_id=r["material_id"], product_line="UNKNOWN"); db.add(p); db.flush()
        db.merge(FactPABMonthly(
            country_id=c.id, product_id=p.id, month=r["month"],
            lp_qty=r["lp_qty"], inventory_qty=r["inventory_qty"],
            open_po_qty=r["open_po_qty"], receipts_qty=r["receipts_qty"]
        ))
    db.commit(); db.close()
