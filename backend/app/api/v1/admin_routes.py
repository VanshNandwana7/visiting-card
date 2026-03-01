# backend/app/api/v1/admin_routes.py

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.schemas.user_schema import UserResponse
from app.services.admin_service import get_all_users
from app.core.dependencies import get_admin_user

router = APIRouter()

@router.get("/users", response_model=List[UserResponse])
def list_users(
    db: Session = Depends(get_db),
    current_admin=Depends(get_admin_user),
):
    return get_all_users(db)