"""Backward-compatible dependency helpers for the application."""

from app.api.deps import get_db_session

__all__ = ["get_db_session"]
