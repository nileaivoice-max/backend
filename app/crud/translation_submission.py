from __future__ import annotations

from sqlalchemy.orm import Session

from app.repositories.translation_submission_repository import TranslationSubmissionRepository


class TranslationSubmissionCRUD:
    """Explicit CRUD wrapper for translation submissions."""

    def __init__(self, db: Session) -> None:
        self.repository = TranslationSubmissionRepository(db)

    def get(self, submission_id: int):
        return self.repository.get(submission_id)

    def list(self, *, page: int = 1, size: int = 25, query: str | None = None, status: str | None = None):
        return self.repository.list(page=page, size=size, query=query, status=status)

    def create(self, submission):
        return self.repository.create(submission)

    def update(self, submission):
        return self.repository.update(submission)

    def delete(self, submission) -> None:
        self.repository.delete(submission)
