import cv2
import pytesseract

# Set the path to tesseract.exe
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

img = cv2.imread("textDetect.jpg")

# Extract text
text = pytesseract.image_to_string(img)

print(text)
