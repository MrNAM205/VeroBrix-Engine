import pytesseract
from PIL import Image
import os
from modules.logger import system_logger
from PyPDF2 import PdfReader # New import

class DocumentParser:
    def __init__(self):
        # Ensure Tesseract is installed and accessible in PATH
        # pytesseract.pytesseract.tesseract_cmd = r'/usr/bin/tesseract' # Example path, adjust as needed
        pass

    def ocr_image(self, image_path):
        """Performs OCR on an image file and returns the extracted text."""
        if not os.path.exists(image_path):
            system_logger.error(f"Image file not found: {image_path}")
            return None
        try:
            text = pytesseract.image_to_string(Image.open(image_path))
            system_logger.info(f"OCR successful for {image_path}")
            return text
        except Exception as e:
            system_logger.error(f"Error during OCR for {image_path}: {e}")
            return None

    def extract_text_from_pdf(self, pdf_path):
        """Extracts text from a PDF file."""
        if not os.path.exists(pdf_path):
            system_logger.error(f"PDF file not found: {pdf_path}")
            return None
        try:
            reader = PdfReader(pdf_path)
            text = ""
            for page in reader.pages:
                text += page.extract_text() or ""
            system_logger.info(f"Text extraction successful for PDF: {pdf_path}")
            return text
        except Exception as e:
            system_logger.error(f"Error extracting text from PDF {pdf_path}: {e}")
            return None

    def identify_remittance_slip(self, text):
        """Basic heuristic to identify if text resembles a remittance slip."""
        text_lower = text.lower()
        keywords = ["remit", "payment due", "account number", "amount due", "please pay", "return this portion"]
        
        if any(keyword in text_lower for keyword in keywords):
            system_logger.info("Text contains remittance slip keywords.")
            # Further heuristics could involve regex for account numbers, amounts, etc.
            return True
        system_logger.info("Text does not appear to be a remittance slip (basic check).")
        return False

# Singleton instance
document_parser = DocumentParser()