import pytest

from app.services.task_service import (validate_title,create_task,get_tasks)


def test_empty_title():
    with pytest.raises(ValueError):
        validate_title("")


def test_blank_title():
    with pytest.raises(ValueError):
        validate_title("   ")


def test_create_task():
    task = create_task(
        user_id=1,
        title="Apprendre FastAPI",
        description="Réviser les API REST"
    )

    assert task.user_id == 1
    assert task.title == "Apprendre FastAPI"
    assert task.description == "Réviser les API REST"


def test_default_status():
    task = create_task(
        user_id=1,
        title="Apprendre Python"
    )

    assert task.status == "pending"

def test_get_tasks():
    tasks = [
        create_task(user_id=1, title="Apprendre Python"),
        create_task(user_id=1, title="Apprendre FastAPI"),
        create_task(user_id=2, title="Apprendre Java")
    ]

    result = get_tasks(tasks, user_id=1)

    assert len(result) == 2
    assert all(task.user_id == 1 for task in result)