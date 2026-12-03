import pytest

from app.services.task_service import validate_title, create_task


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