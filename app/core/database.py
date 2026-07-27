from sqlalchemy import create_engine
from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import declarative_base, sessionmaker
import time

from app.core.config import get_settings

settings = get_settings()

connect_args = {}
if settings.database_url.startswith("sqlite"):
    connect_args = {"check_same_thread": False}

engine = create_engine(settings.database_url, connect_args=connect_args, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def wait_for_db(retries: int = 10, delay: float = 1.0) -> None:
    last_error = None
    for attempt in range(1, retries + 1):
        try:
            with engine.connect():
                return
        except OperationalError as exc:
            last_error = exc
            if attempt == retries:
                break
            time.sleep(delay)
    raise last_error


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db() -> None:
    wait_for_db()
    Base.metadata.create_all(bind=engine)
