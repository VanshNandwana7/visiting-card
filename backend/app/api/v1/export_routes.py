# backend/app/api/v1/export_routes.py

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from fastapi.responses import FileResponse

from app.core.database import get_db
from app.services.export_service import generate_excel_file
from app.core.dependencies import get_current_user

router = APIRouter()

@router.get("/excel")
def export_excel(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    file_path = generate_excel_file(db, current_user.id)

    return FileResponse(
        file_path,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        filename="export.xlsx",
    )