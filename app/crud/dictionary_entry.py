from __future__ import annotations

from sqlalchemy.orm import Session

from app.repositories.dictionary_entry_repository import DictionaryEntryRepository


class DictionaryEntryCRUD:
    """Explicit CRUD wrapper for dictionary entries."""

    def __init__(self, db: Session) -> None:
        self.repository = DictionaryEntryRepository(db)

    def get(self, entry_id: int):
        return self.repository.get(entry_id)

    def list(self, *, page: int = 1, size: int = 25, query: str | None = None, language_id: int | None = None, entry_type: str | None = None, verified: bool | None = None):
        return self.repository.list(page=page, size=size, query=query, language_id=language_id, entry_type=entry_type, verified=verified)

    def create(self, entry):
        return self.repository.create(entry)

    def update(self, entry):
        return self.repository.update(entry)

    def delete(self, entry) -> None:
        self.repository.delete(entry)
