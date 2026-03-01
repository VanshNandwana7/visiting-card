from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session
from typing import List
import shutil
import os
import uuid

from app.core.database import get_db
from app.models.card import Card
from app.models.user import User
from app.api.routes_auth import get_current_active_user
from app.schemas.card import CardCreate, CardUpdate, CardInDB, ExtractionResult
from app.services.ocr_service import extract_card_info

router = APIRouter()

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
UPLOAD_DIR = os.path.join(BASE_DIR, "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload", response_model=ExtractionResult)
async def upload_card(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_active_user)
):
    # Save file temporarily
    file_ext = file.filename.split(".")[-1]
    unique_filename = f"{uuid.uuid4().hex}.{file_ext}"
    file_path = os.path.join(UPLOAD_DIR, unique_filename)
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    # Process image with Gemini API
    result = extract_card_info(file_path)
    
    if result["status"] == "failed":
        print(f"Failed extraction details: {result}")
        raise HTTPException(status_code=500, detail=result.get("error", "Unknown error in OCR"))
        
    return result

@router.post("/bulk-save", response_model=List[CardInDB])
def bulk_save_cards(
    cards: List[CardCreate],
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    saved_cards = []
    for card_data in cards:
        # Generate serial number
        # e.g VCE-2023-XXXX
        last_card = db.query(Card).order_by(Card.id.desc()).first()
        serial_id = (last_card.id + 1) if last_card else 1
        serial_number = f"VCE-{serial_id:05d}"
        
        db_card = Card(
            **card_data.model_dump(),
            serial_number=serial_number,
            uploaded_by=current_user.id
        )
        db.add(db_card)
        db.commit()
        db.refresh(db_card)
        saved_cards.append(db_card)
        
    return saved_cards

@router.get("/", response_model=List[CardInDB])
def list_cards(
    skip: int = 0, limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    cards = db.query(Card).offset(skip).limit(limit).all()
    return cards
