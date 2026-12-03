# def validate_title(title: str):
#     pass ==================================== RED 

from app.models import Task


def validate_title(title: str) -> None:
    if not title.strip():
        raise ValueError("Le titre ne peut pas être vide.")


def create_task(
    user_id: int,
    title: str,
    description: str | None = None
) -> Task:

    validate_title(title)

    task = Task(
        user_id=user_id,
        title=title,
        description=description,
        status="pending"
    )

    return task


def get_tasks(tasks: list[Task], user_id: int) -> list[Task]:
    result = []

    for task in tasks:
        if task.user_id == user_id:
            result.append(task)

    return result


def verify_task_owner(task: Task, user_id: int) -> None:
    if task.user_id != user_id:
        raise PermissionError(
            "Vous n'avez pas accès à cette tâche."
        )

def update_task(
    task: Task,
    user_id: int,
    title: str | None = None,
    status: str | None = None
) -> Task:
    pass