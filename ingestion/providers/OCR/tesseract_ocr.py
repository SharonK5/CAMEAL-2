# ingestion/providers/OCR/tesseract_ocr.py
class TesseractOCR:
    def ocr_image(self, image_bytes: bytes) -> str:
        return "OCR text from Tesseract (dummy)"
