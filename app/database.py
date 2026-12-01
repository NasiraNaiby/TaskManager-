from pathlib import Path 
from sqlalchemy import create_engine, event 
from sqlalchemy.orm import DeclarativeBase, sessionmaker

BASE_DIR = Path(__file__).resolve().parent.parent

DATABASE_URL = f"sqlite:///{BASE_DIR / 'task_manager.db'}"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

@event.listens_for(engine, "connect")
def enable_foreign_keys(dbapi_connection, connection_record):
    dbapi_connection.execute("PRAGMA foreign_keys=ON")

SessionLocal = sessionmaker(
    bind = engine,
    autoflush = False 
)

class Base(DeclarativeBase):
    pass

def get_db():
    db =  SessionLocal()
    try:
        yield db
    finally:
        db.close()



#to test connection of sql and sqlalchemy --   python -c "from app.database import engine ; from sqlalchemy import text; conn = engine.connect(); print(conn.execute(text('Select 1')).scalar());conn.close()"