import openpyxl
from io import BytesIO
from typing import List
from app.models.card import Card

def generate_multi_sheet_excel(cards: List[Card]) -> BytesIO:
    wb = openpyxl.Workbook()
    # Remove default sheet
    default_sheet = wb.active
    wb.remove(default_sheet)
    
    categories = ["Retailer", "Wholesaler", "Designer", "Manufacturer", "Association Member", "Uncategorized"]
    
    for category in categories:
        ws = wb.create_sheet(title=category)
        headers = ["Serial Number", "Company Name", "Owner Name", "Phone Numbers", "Email", "Company Address", "City", "State", "Pincode", "Added On"]
        ws.append(headers)
        
        # Filter cards for this category
        cat_cards = [c for c in cards if c.category == category or (category == "Uncategorized" and not c.category)]
        
        for card in cat_cards:
            ws.append([
                card.serial_number,
                card.company_name,
                card.owner_name,
                card.phone_numbers,
                card.email,
                card.company_address,
                card.city,
                card.state,
                card.pincode,
                card.created_at.strftime("%Y-%m-%d %H:%M:%S") if card.created_at else ""
            ])
            
    # Auto-adjust column widths
    for sheet in wb.sheetnames:
        ws = wb[sheet]
        for col in ws.columns:
            max_length = 0
            column = col[0].column_letter # Get the column name
            for cell in col:
                try: # Necessary to avoid error on empty cells
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = (max_length + 2)
            ws.column_dimensions[column].width = adjusted_width

    output = BytesIO()
    wb.save(output)
    output.seek(0)
    return output
