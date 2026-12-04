from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.security import get_current_user_id
from app.database import get_db
from app.repo import task_repo
from app.services import task_service
from app.schemas.task_schema import (
    TaskCreate,
    TaskUpdate,
    TaskResponse
)

router = APIRouter(prefix="/tasks", tags=["Tasks"])


# for : authentication will be implemented next
# def get_current_user_id() -> int:
#     raise HTTPException(
#         status_code=503,
#         detail="Authentification non configurée"
#     )


# CREATE
@router.post("/", response_model=TaskResponse, status_code=201)
def create_task(
    data: TaskCreate,
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user_id)
):
    try:
        task = task_service.create_task(
            user_id=user_id,
            title=data.title,
            description=data.description
        )
        task.due_at = data.due_at

        return task_repo.create(db, task)

    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))


# READ ALL
@router.get("/", response_model=list[TaskResponse])
def get_tasks(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user_id)
):
    return task_repo.get_all(db, user_id, skip, limit)


# READ ONE
@router.get("/{task_id}", response_model=TaskResponse)
def get_task(
    task_id: int,
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user_id)
):
    task = task_repo.get_by_id(db, task_id, user_id)

    if task is None:
        raise HTTPException(404, "Tâche introuvable")

    return task


# UPDATE
@router.patch("/{task_id}", response_model=TaskResponse)
def update_task(
    task_id: int,
    data: TaskUpdate,
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user_id)
):
    task = task_repo.get_by_id(db, task_id, user_id)

    if task is None:
        raise HTTPException(404, "Tâche introuvable")

    try:
        task_service.update_task(
            task,
            user_id=user_id,
            title=data.title,
            status=data.status
        )

        if "description" in data.model_fields_set:
            task.description = data.description

        if "due_at" in data.model_fields_set:
            task.due_at = data.due_at

        return task_repo.update(db, task)

    except ValueError as e:
        raise HTTPException(422, str(e))


# DELETE
@router.delete("/{task_id}", status_code=204)
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user_id)
):
    task = task_repo.get_by_id(db, task_id, user_id)

    if task is None:
        raise HTTPException(404, "Tâche introuvable")

    task_service.verify_task_owner(task, user_id)
    task_repo.delete(db, task)