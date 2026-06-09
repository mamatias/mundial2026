from datetime import timedelta

from sqlalchemy.orm import Session

from backend.core.security import create_access_token, get_password_hash, verify_password
from backend.repositories.user import UserRepository


class AuthService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.user_repo = UserRepository(db)

    def authenticate(self, username: str, password: str):
        user = self.user_repo.get_by_username(username=username)
        if not user:
            return None
        if not verify_password(password, user.pwd):
            return None
        return user

    def login(self, username: str, password: str) -> dict | None:
        user = self.authenticate(username, password)
        if not user:
            return None
        access_token = create_access_token(subject=user.username, expires_delta=timedelta(minutes=60))
        return {"access_token": access_token, "token_type": "bearer"}

    def change_password(self, user, current_password: str, new_password: str):
        if not verify_password(current_password, user.pwd):
            return None
        password_hash = get_password_hash(new_password)
        return self.user_repo.update_password(user, password_hash)
