import os
from pathlib import Path

import cv2
import pytesseract

windows_install = Path(r"C:\Program Files\Tesseract-OCR\tesseract.exe")
if os.getenv("TESSERACT_CMD"):
    pytesseract.pytesseract.tesseract_cmd = os.environ["TESSERACT_CMD"]
elif os.name == "nt" and windows_install.is_file():
    pytesseract.pytesseract.tesseract_cmd = str(windows_install)


def extract_text(image_path: str) -> str:
    img = cv2.imread(image_path)
    if img is None:
        return ""

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)[1]

    custom_config = r'--oem 3 --psm 6'
    text = pytesseract.image_to_string(gray, config=custom_config)

    # ✅ light cleanup
    lines = [line.strip() for line in text.split("\n") if len(line.strip()) > 5]
    cleaned_text = " ".join(lines)

    return cleaned_text

