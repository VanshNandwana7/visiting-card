# backend/app/api/v1/card_routes.py

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.schemas.card_schema import CardResponse
from app.services.card_service import get_cards_by_user
from app.core.dependencies import get_current_user

router = APIRouter()

@router.get("/", response_model=List[CardResponse])
def get_user_cards(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return get_cards_by_user(db, current_user.id)