from fastapi import FastAPI

app = FastAPI(
    title="Task Manager API",
    description="API REST de gestion des tâches",
    version="0.1.0"
)


@app.get("/")
def home():
    return {
        "message": "Bienvenue dans l'API de gestion des tâches"
    }


@app.get("/health")
def health_check():
    return {
        "status": "ok"
    }