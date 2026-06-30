from __future__ import annotations

from sqlalchemy.orm import Session

from app.repositories.language_repository import LanguageRepository


class LanguageCRUD:
    """Explicit CRUD wrapper for languages."""

    def __init__(self, db: Session) -> None:
        self.repository = LanguageRepository(db)

    def get(self, language_id: int):
        return self.repository.get(language_id)

    def list(self, *, page: int = 1, size: int = 25, query: str | None = None):
        return self.repository.list(page=page, size=size, query=query)

    def get_by_code(self, code: str):
        return self.repository.get_by_code(code)

    def create(self, language):
        return self.repository.create(language)

    def update(self, language):
        return self.repository.update(language)

    def delete(self, language) -> None:
        self.repository.delete(language)
