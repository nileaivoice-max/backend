from __future__ import annotations

from sqlalchemy.orm import Session

from app.repositories.contact_repository import ContactRepository


class ContactCRUD:
    """Explicit CRUD wrapper for contacts."""

    def __init__(self, db: Session) -> None:
        self.repository = ContactRepository(db)

    def get(self, contact_id: int):
        return self.repository.get(contact_id)

    def list(self, *, page: int = 1, size: int = 25, query: str | None = None, resolved: bool | None = None):
        return self.repository.list(page=page, size=size, query=query, resolved=resolved)

    def create(self, contact):
        return self.repository.create(contact)

    def update(self, contact):
        return self.repository.update(contact)

    def delete(self, contact) -> None:
        self.repository.delete(contact)
