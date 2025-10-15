from PIL import Image
import pytesseract

def extract_text(image_path: str, lang: str = "eng") -> str:
    """Extract text from an image file using Tesseract."""
    try:
        image = Image.open(image_path)
        text = pytesseract.image_to_string(image, lang=lang)
        return text.strip()
    except Exception as e:
        print(f"Error reading {image_path}: {e}")
        return ""
