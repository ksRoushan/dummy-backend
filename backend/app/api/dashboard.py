
from fastapi import APIRouter
from app.database import SessionLocal
from app.models.fact_pab_monthly import FactPABMonthly
router = APIRouter(prefix="/dashboard")
@router.get("/summary")
def summary():
    db = SessionLocal()
    rows = db.query(FactPABMonthly).all()
    db.close()
    return rows
