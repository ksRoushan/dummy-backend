
from fastapi import APIRouter
from fastapi.responses import StreamingResponse
import io
router = APIRouter(prefix="/export")
@router.get("/excel")
def excel():
    buf = io.StringIO(); buf.write("stub")
    return StreamingResponse(iter([buf.getvalue()]), media_type="text/plain")
