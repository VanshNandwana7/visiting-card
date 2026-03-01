from pydantic import BaseModel, EmailStr
from typing import List, Optional
from datetime import datetime

class CardBase(BaseModel):
    company_name: Optional[str] = None
    company_address: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    pincode: Optional[str] = None
    owner_name: Optional[str] = None
    phone_numbers: Optional[str] = None
    email: Optional[EmailStr] = None
    category: Optional[str] = None
    raw_text: Optional[str] = None

class CardCreate(CardBase):
    pass

class CardUpdate(CardBase):
    pass

class CardInDB(CardBase):
    id: int
    serial_number: str
    image_path: Optional[str]
    created_at: datetime
    uploaded_by: int

    class Config:
        from_attributes = True

class ExtractionResult(BaseModel):
    status: str
    data: Optional[CardBase]
    error: Optional[str] = None
