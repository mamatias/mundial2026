from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.api.deps import get_current_user, get_db
from backend.schemas.auth import ChangePasswordRequest, LoginRequest, Token
from backend.services.auth import AuthService
from backend.schemas.user import UserOut

router = APIRouter()


@router.post("/login", response_model=Token)
def login(data: LoginRequest, db: Session = Depends(get_db)):
    auth_service = AuthService(db)
    token = auth_service.login(data.username, data.password)
    if not token:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return token


@router.post("/change-password", response_model=UserOut)
def change_password(
    data: ChangePasswordRequest,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    auth_service = AuthService(db)
    user = auth_service.change_password(current_user, data.current_password, data.new_password)
    if not user:
        raise HTTPException(status_code=400, detail="Current password is incorrect")
    return user
