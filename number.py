import re
import csv
from PyPDF2 import PdfReader
from PIL import Image
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def get_numbers(text):
    return re.findall(r"\d+", text)

def pdf_numbers(pdf_file):
    reader = PdfReader(pdf_file)
    all_text = ""
    for pg in reader.pages:
        t = pg.extract_text()
        if t:
            all_text += t
    return get_numbers(all_text)

def image_numbers(img_file):
    img = Image.open(img_file)
    text = pytesseract.image_to_string(img)
    return get_numbers(text)

def save_csv(nums):
    with open("output.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["numbers"])
        for n in nums:
            w.writerow([n])
    print("csv save ho gyi!")

def extract_file(file_name):
    if file_name.endswith(".pdf"):
        print("pdf read ho rhi...")
        return pdf_numbers(file_name)
    else:
        print("image read ho rhi...")
        return image_numbers(file_name)

file_name = "data.png"

nums = extract_file(file_name)
print("Total:", len(nums))
print(nums)

save_csv(nums)

