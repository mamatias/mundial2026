from fastapi import Depends, HTTPException, Security
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError
from sqlalchemy.orm import Session

from backend.core.security import decode_access_token
from backend.database.session import SessionLocal
from backend.models.user import User
from backend.repositories.user import UserRepository

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def get_db() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_current_user(token: str = Security(oauth2_scheme), db: Session = Depends(get_db)) -> User:
    try:
        username = decode_access_token(token)
    except JWTError:
        raise HTTPException(status_code=401, detail="Could not validate credentials")
    if not username:
        raise HTTPException(status_code=401, detail="Could not validate credentials")
    user = UserRepository(db).get_by_username(username=username)
    if not user:
        raise HTTPException(status_code=401, detail="Could not validate credentials")
    return user
