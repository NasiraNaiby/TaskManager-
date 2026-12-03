import pytest

from app.services.task_service import (validate_title,create_task,get_tasks,verify_task_owner,update_task)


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



def test_task_ownership():
    task = create_task(
        user_id=1,
        title="Apprendre FastAPI"
    )

    with pytest.raises(PermissionError):
        verify_task_owner(task, user_id=2)


def test_owner_can_access_task():
    task = create_task(
        user_id=1,
        title="Apprendre FastAPI"
    )

    verify_task_owner(task, user_id=1)


def test_update_task():
    task = create_task(
        user_id=1,
        title="Apprendre Python"
    )

    updated_task = update_task(
        task,
        user_id=1,
        title="Apprendre FastAPI",
        status="completed"
    )

    assert updated_task.title == "Apprendre FastAPI"
    assert updated_task.status == "completed"

def test_invalid_status():
    task = create_task(
        user_id=1,
        title="Apprendre Python"
    )

    with pytest.raises(ValueError):
        update_task(
            task,
            user_id=1,
            status="invalid"
        )