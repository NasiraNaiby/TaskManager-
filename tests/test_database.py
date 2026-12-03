import pytest

from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker
from sqlalchemy.exc import IntegrityError

from app.database import Base
from app.models import User, Task, Reminder, Notification


@pytest.fixture
def db():
    engine = create_engine("sqlite:///:memory:")

    @event.listens_for(engine, "connect")
    def enable_foreign_keys(connection, record):
        connection.execute("PRAGMA foreign_keys=ON")

    Base.metadata.create_all(engine)

    Session = sessionmaker(bind=engine)
    session = Session()

    try:
        yield session
    finally:
        session.close()
        engine.dispose()

def test_create_user(db):
    user = User(
        username="testuser",
        email="test@example.com",
        password_hash="fake_test_hash"
    )

    db.add(user)
    db.commit()

    assert user.user_id is not None
    assert user.username == "testuser"
    assert db.query(User).count() == 1

def test_create_task(db):
    user = User(
        username="testuser",
        email="test@example.com",
        password_hash="fake_test_hash"
    )

    db.add(user)
    db.commit()

    task = Task(
        title="Apprendre FastAPI",
        user_id=user.user_id
    )

    db.add(task)
    db.commit()

    assert task.task_id is not None
    assert task.status == "pending"
    assert task.user_id == user.user_id

def test_invalid_foreign_key(db):
    task = Task(
        title="Invalid task",
        user_id=999
    )

    db.add(task)

    with pytest.raises(IntegrityError):
        db.commit()

    db.rollback()

def test_invalid_task_status(db):
    user = User(
        username="testuser",
        email="test@example.com",
        password_hash="fake_test_hash"
    )

    db.add(user)
    db.commit()

    task = Task(
        title="Test task",
        user_id=user.user_id,
        status="invalid"
    )

    db.add(task)

    with pytest.raises(IntegrityError):
        db.commit()

    db.rollback()

def test_cascade_delete(db):
    user = User(
        username="testuser",
        email="test@example.com",
        password_hash="fake_test_hash"
    )

    db.add(user)
    db.commit()

    task = Task(
        title="Test task",
        user_id=user.user_id
    )

    db.add(task)
    db.commit()

    db.delete(user)
    db.commit()

    assert db.query(User).count() == 0
    assert db.query(Task).count() == 0



def test_duplicate_email(db):
    user1 = User(
        username="user1",
        email="test@example.com",
        password_hash="fake_hash_1"
    )

    user2 = User(
        username="user2",
        email="test@example.com",
        password_hash="fake_hash_2"
    )

    db.add(user1)
    db.commit()

    db.add(user2)

    with pytest.raises(IntegrityError):
        db.commit()

    db.rollback()