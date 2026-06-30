from __future__ import annotations

from sqlalchemy.orm import Session

from app.repositories.auth_repository import AuthRepository


class AuthCRUD:
    """Thin CRUD wrapper around auth repository operations."""

    def __init__(self, db: Session) -> None:
        self.repository = AuthRepository(db)

    def get_user_by_email(self, email: str):
        return self.repository.get_user_by_email(email)

    def get_user_by_username(self, username: str):
        return self.repository.get_user_by_username(username)

    def get_user_by_id(self, user_id: int):
        return self.repository.get_user_by_id(user_id)

    def create_user(self, user):
        return self.repository.create_user(user)

    def update_user(self, user):
        return self.repository.update_user(user)

    def get_refresh_token(self, token: str):
        return self.repository.get_refresh_token(token)

    def create_refresh_token(self, user, token: str, expires_at):
        return self.repository.create_refresh_token(user=user, token=token, expires_at=expires_at)

    def revoke_refresh_token(self, token: str) -> None:
        self.repository.revoke_refresh_token(token)

    def get_role_by_name(self, name: str):
        return self.repository.get_role_by_name(name)

    def get_user_by_verification_token(self, token: str):
        return self.repository.get_user_by_verification_token(token)

    def get_user_by_reset_token(self, token: str):
        return self.repository.get_user_by_reset_token(token)
