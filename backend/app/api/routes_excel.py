from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.user import User
from app.models.card import Card
from app.api.routes_auth import get_current_active_user
from app.services.excel_service import generate_multi_sheet_excel

from fastapi.security import OAuth2PasswordBearer
from app.core import security
from app.core.config import settings

router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl=f"{settings.API_V1_STR}/auth/login", auto_error=False)

def get_current_user_from_query(
    db: Session = Depends(get_db),
    token: str = None,
    header_token: str = Depends(oauth2_scheme)
):
    use_token = token or header_token
    if not use_token:
        raise HTTPException(status_code=401, detail="Not authenticated")
        
    try:
        payload = security.jwt.decode(use_token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise HTTPException(status_code=401, detail="Invalid token")
    except security.jwt.JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")
        
    user = db.query(User).filter(User.email == email).first()
    if user is None or not user.is_active:
        raise HTTPException(status_code=401, detail="Inactive user")
    return user

@router.get("/download")
def download_excel(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user_from_query)
):
    cards = db.query(Card).all()
    if not cards:
        raise HTTPException(status_code=404, detail="No cards found to export")
        
    excel_file = generate_multi_sheet_excel(cards)
    
    return StreamingResponse(
        excel_file,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": "attachment; filename=visiting_cards_export.xlsx"}
    )
