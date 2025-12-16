
from fastapi import FastAPI
from app.api.health import router as health
from app.api.dashboard import router as dash
from app.api.filters import router as filters
from app.api.export import router as export
app = FastAPI(title="PAB Backend")
app.include_router(health); app.include_router(dash); app.include_router(filters); app.include_router(export)
