from typing import Generator

from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.core.security.auth import get_current_user, require_role

__all__ = ["get_db_session", "get_current_user", "require_role"]


def get_db_session() -> Generator[Session, None, None]:
    yield from get_db()


get_current_user_dep = Depends(get_current_user)
require_admin = Depends(require_role("Admin"))
