from fastapi import FastAPI
from app.routes.meetings import router

app = FastAPI(title="Event Sync Service")

app.include_router(router, prefix="/api/meetings")
