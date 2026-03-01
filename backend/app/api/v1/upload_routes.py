# backend/app/api/v1/upload_routes.py

from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services.upload_service import process_uploaded_card
from app.core.dependencies import get_current_user

router = APIRouter()

@router.post("/")
async def upload_card(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Only image files allowed")

    task_id = await process_uploaded_card(db, file, current_user.id)

    return {
        "status": "processing",
        "task_id": task_id,
    }