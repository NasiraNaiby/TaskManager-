import logging
import time

from fastapi import FastAPI, Request
from app.routers.task_router import router as task_router
from app.routers.auth_router import router as auth_router

app = FastAPI(
    title="Task Manager API",
    description="API REST de gestion des tâches",
    version="0.1.0"
)

# Configuration des logs
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("task_manager")


# Middleware de monitoring
@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.perf_counter()

    try:
        response = await call_next(request)
    except Exception:
        logger.error(
            "Internal error: %s %s",
            request.method,
            request.url.path
        )
        raise

    duration = (time.perf_counter() - start_time) * 1000

    logger.info(
        "%s %s | Status: %s | Duration: %.2f ms",
        request.method,
        request.url.path,
        response.status_code,
        duration
    )

    return response


app.include_router(task_router)
app.include_router(auth_router)


@app.get("/")
def home():
    return {"message": "Bienvenue dans l'API de gestion des tâches"}


@app.get("/health")
def health_check():
    return {"status": "ok"}