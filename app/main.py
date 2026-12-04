from fastapi import FastAPI
from app.routers.task_router import router as task_router
from app.routers.auth_router import router as auth_router

app = FastAPI(
    title="Task Manager API",
    description="API REST de gestion des tâches",
    version="0.1.0"
)

app.include_router(task_router)
app.include_router(auth_router)


@app.get("/")
def home():
    return {
        "message": "Bienvenue dans l'API de gestion des tâches"
    }


@app.get("/health")
def health_check():
    return {"status": "ok"}