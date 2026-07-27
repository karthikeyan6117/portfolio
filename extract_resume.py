import pdfplumber
import os

pdf_path = r'e:\KARTHIKEYAN A - resume.pdf'
print(f"File exists: {os.path.exists(pdf_path)}")
print(f"File size: {os.path.getsize(pdf_path)} bytes")

try:
    with pdfplumber.open(pdf_path) as pdf:
        print(f"Number of pages: {len(pdf.pages)}")
        for i, page in enumerate(pdf.pages):
            text = page.extract_text()
            print(f"\n=== PAGE {i+1} ===\n")
            print(text if text else "No text extracted")
except Exception as e:
    print(f"Error: {e}")
