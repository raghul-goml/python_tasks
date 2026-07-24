import time

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text

from app.api.ticket_routes import router as ticket_router
from app.db.session import get_engine
from app.core.config import settings
from app.api.ai import router as ai_router


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    debug=settings.debug,
    description="Ticket CRUD API for AI Service Desk"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins or ["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(ticket_router)
app.include_router(ai_router)


@app.middleware("http")
async def response_time_middleware(request: Request, call_next):
    start = time.perf_counter()
    response = await call_next(request)
    end = time.perf_counter()
    elapsed = (end - start) * 1000
    response.headers["X-Response-Time-ms"] = f"{elapsed:.2f}"
    return response


@app.on_event("startup")
async def startup_database_check() -> None:
    engine = get_engine()

    async with engine.connect() as connection:
        await connection.execute(text("SELECT 1"))


@app.on_event("shutdown")
async def shutdown_database() -> None:
    engine = get_engine()
    await engine.dispose()


@app.get("/", tags=["Root"])
def home():
    return {
        "message": f"{settings.app_name} is running",
        "version": settings.app_version,
        "documentation": "/docs"
    }


@app.get("/health", tags=["Health"])
def health_check():
    return {
        "status": "healthy"
    }