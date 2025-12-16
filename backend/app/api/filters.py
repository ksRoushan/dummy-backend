
from fastapi import APIRouter
router = APIRouter(prefix="/filters")
@router.get("/countries")
def countries(): return []
