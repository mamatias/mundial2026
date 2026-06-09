from sqlalchemy.orm import Session

from backend.models.user import User


class UserRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_by_username(self, username: str) -> User | None:
        return self.db.query(User).filter(User.username == username).first()

    def get_by_id(self, user_id: str) -> User | None:
        return self.db.query(User).filter(User.id == user_id).first()

    def update_password(self, user: User, new_password_hash: str) -> User:
        user.pwd = new_password_hash
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user

    def create(self, username: str, password_hash: str, display_name: str | None = None) -> User:
        user = User(username=username, pwd=password_hash, display_name=display_name)
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user
