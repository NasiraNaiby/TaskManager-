from sqlalchemy.orm import Session
from app.models import Task


#here , this function is to  CREATE a new task 
def create(db: Session, task: Task) -> Task:
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


# READ ALL
def get_all(
    db: Session,
    user_id: int,
    skip: int = 0,
    limit: int = 20,
    status: str | None = None
) -> list[Task]:

    query = db.query(Task).filter(Task.user_id == user_id)

    if status is not None:
        query = query.filter(Task.status == status)

    return (
        query.order_by(Task.task_id)
        .offset(skip)
        .limit(limit)
        .all()
    )

#this func is for  READ ONE
def get_by_id(
    db: Session,
    task_id: int,
    user_id: int
) -> Task | None:

    return (
        db.query(Task)
        .filter(
            Task.task_id == task_id,
            Task.user_id == user_id
        )
        .first()
    )


#this is for  UPDATE
def update(db: Session, task: Task) -> Task:
    db.commit()
    db.refresh(task)
    return task


# here i did the DELETE
def delete(db: Session, task: Task) -> None:
    db.delete(task)
    db.commit()