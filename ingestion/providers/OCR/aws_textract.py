# ingestion/providers/OCR/aws_textract.py
class AWSTextract:
    def ocr_image(self, image_bytes: bytes) -> str:
        return "OCR text from AWS Textract (dummy)"
