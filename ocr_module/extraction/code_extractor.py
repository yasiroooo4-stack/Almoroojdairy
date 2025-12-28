import pytesseract
from ocr_module.preprocessing.image_processor import preprocess_image


class CodeExtractor:
    def extract_with_details(self, image_path: str) -> dict:
        gray = preprocess_image(image_path)
        text = pytesseract.image_to_string(gray)
        return {"raw_text": text.strip(), "confidence": None}
