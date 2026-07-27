from pdf2image import convert_from_path
import pytesseract
import os

pdf_path = r'e:\KARTHIKEYAN A - resume.pdf'

try:
    # Convert PDF pages to images
    images = convert_from_path(pdf_path)
    print(f"Converted {len(images)} pages to images\n")
    
    # Extract text using OCR
    full_text = ""
    for i, image in enumerate(images):
        print(f"=== PAGE {i+1} ===\n")
        text = pytesseract.image_to_string(image)
        print(text)
        full_text += text + "\n"
        
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
