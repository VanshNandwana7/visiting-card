from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from app.core.database import Base
from datetime import datetime

class Card(Base):
    __tablename__ = "cards"

    id = Column(Integer, primary_key=True, index=True)
    serial_number = Column(String, unique=True, index=True)
    
    # Core Data
    company_name = Column(String, nullable=True)
    company_address = Column(Text, nullable=True)
    city = Column(String, nullable=True)
    state = Column(String, nullable=True)
    pincode = Column(String, nullable=True)
    owner_name = Column(String, nullable=True)
    phone_numbers = Column(String, nullable=True) # Comma separated or JSON string
    email = Column(String, nullable=True)
    
    # Classification (Retailer, Wholesaler, Designer, Manufacturer, Association Member)
    category = Column(String, nullable=True, index=True)
    
    # Status
    raw_text = Column(Text, nullable=True)
    image_path = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Who uploaded
    uploaded_by = Column(Integer, ForeignKey("users.id"))
    uploader = relationship("User")
