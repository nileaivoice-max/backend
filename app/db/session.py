from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.config import get_settings
from app.db.base import Base
import app.models  # noqa: F401

settings = get_settings()

BASE_DIR = Path(__file__).resolve().parents[2]

if settings.app_env == "test":
    DATABASE_URL = f"sqlite:///{BASE_DIR / 'test.db'}"
elif settings.app_env in {"development", "local"}:
    DATABASE_URL = f"sqlite:///{BASE_DIR / 'dev.db'}"
else:
    DATABASE_URL = (
        f"mysql+mysqldb://{settings.db_user}:{settings.db_password}@{settings.db_host}:{settings.db_port}/{settings.db_name}"
    )

connect_args = {}
if DATABASE_URL.startswith("sqlite"):
    connect_args = {"check_same_thread": False}

if settings.app_env == "test":
    test_db_path = BASE_DIR / "test.db"
    if test_db_path.exists():
        test_db_path.unlink()

engine = create_engine(
    DATABASE_URL,
    future=True,
    pool_pre_ping=True,
    connect_args=connect_args,
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, future=True)

if settings.app_env in {"development", "local", "test"}:
    Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
