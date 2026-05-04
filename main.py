from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.database import init_db
from app.routes.aspirantes import router as aspirantes_router
from app.routes.auth import router as auth_router
from app.services.scheduler import start_scheduler


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    scheduler = start_scheduler()
    yield
    scheduler.shutdown()


app = FastAPI(
    title="Bot Becarios CONAHCYT",
    description="API para registrar aspirantes y notificar inscripciones",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(auth_router)
app.include_router(aspirantes_router)


@app.get("/")
def root():
    return {"message": "Bot Becarios CONAHCYT API"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}