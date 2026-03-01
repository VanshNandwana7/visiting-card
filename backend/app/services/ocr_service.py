import os
from google import genai
from typing import Dict, Any, Optional
from PIL import Image
import json

from app.core.config import settings

def extract_card_info(image_path: str) -> Dict[str, Any]:
    """
    Extracts visiting card details using Gemini Vision API.
    Returns a dictionary matching the Card schemas.
    """
    if not settings.GEMINI_API_KEY:
        return {"error": "GEMINI_API_KEY not configured. Please set the environment variable.", "status": "failed"}
    
    try:
        client = genai.Client(api_key=settings.GEMINI_API_KEY)
        
        prompt = """
        Extract the following details from this visiting card image and return ONLY a valid JSON object.
        You must comprehensively read the entire address and explicitly split it.
        If a field is not found, leave it as null.
        Expected JSON structure:
        {
          "company_name": "Name of the company",
          "company_address": "The specific street address and building number ONLY. Do not include city/state/pin here.",
          "city": "The City name ONLY",
          "state": "The State name ONLY",
          "pincode": "The Postal/PIN code ONLY",
          "owner_name": "Name of the person on the card",
          "phone_numbers": "Comma separated list of phone numbers (e.g., +1234567890, +0987654321)",
          "email": "Email address",
          "category": "Classify the company strictly as one of: Retailer, Wholesaler, Designer, Manufacturer, Association Member. If unsure, return null."
        }
        Do not return markdown formatting, just the raw JSON.
        """
        
        img = Image.open(image_path)
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=[prompt, img]
        )
        
        # Clean the response to ensure it's valid JSON
        text = response.text.strip()
        if text.startswith("```json"):
            text = text[7:]
        if text.endswith("```"):
            text = text[:-3]
            
        data = json.loads(text.strip())
        return {"status": "success", "data": data, "raw_text": response.text}
        
    except Exception as e:
        return {"error": str(e), "status": "failed"}

