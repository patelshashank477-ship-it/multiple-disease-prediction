import pdfplumber
import pytesseract
from PIL import Image
import tempfile
import os
import re

import pytesseract
from PIL import Image

# Tell pytesseract where tesseract.exe is installed:

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"




def extract_text_from_file(file):
    """Extract text from PDF or image file."""
    text = ""
    with tempfile.NamedTemporaryFile(delete=False) as temp:
        temp.write(file.read())
        temp_path = temp.name

    try:
        if file.type == "application/pdf":
            with pdfplumber.open(temp_path) as pdf:
                for page in pdf.pages:
                    text += page.extract_text() + "\n"
        else:
            image = Image.open(temp_path)
            text = pytesseract.image_to_string(image)
    finally:
        os.remove(temp_path)
    return text


def extract_medical_data(text):
    """Extracts every known health parameter from text (for all models)."""
    patterns = {
        # --- Diabetes Model Features ---
        "pregnancies": r"pregnan(cies|cy)[:\s]*([\d.]+)",
        "glucose": r"glucose[:\s]*([\d.]+)",
        "bloodpressure": r"(blood\s*pressure|bp)[:\s]*([\d/]+)",
        "skinthickness": r"skin\s*thickness[:\s]*([\d.]+)",
        "insulin": r"insulin[:\s]*([\d.]+)",
        "bmi": r"bmi[:\s]*([\d.]+)",
        "diabetespedigreefunction": r"diabetes\s*pedigree\s*function[:\s]*([\d.]+)",
        "age": r"age[:\s]*([\d.]+)",

        # --- Heart Disease Features ---
        "sex": r"sex[:\s]*(\d+)",
        "cp": r"chest\s*pain[:\s]*(\d+)",
        "trestbps": r"resting\s*blood\s*pressure[:\s]*([\d.]+)",
        "chol": r"(serum\s*cholesterol|cholesterol)[:\s]*([\d.]+)",
        "fbs": r"fasting\s*blood\s*sugar[:\s]*(\d+)",
        "restecg": r"resting\s*ecg[:\s]*(\d+)",
        "thalach": r"(max.*heart\s*rate|thalach)[:\s]*([\d.]+)",
        "exang": r"exercise\s*induced\s*angina[:\s]*(\d+)",
        "oldpeak": r"oldpeak[:\s]*([\d.]+)",
        "slope": r"slope[:\s]*(\d+)",
        "ca": r"major\s*vessels[:\s]*(\d+)",
        "thal": r"thalassemia[:\s]*(\d+)",

        # --- Breast Cancer Features (all 30 standard ones) ---
        "mean radius": r"mean\s*radius[:\s]*([\d.]+)",
        "mean texture": r"mean\s*texture[:\s]*([\d.]+)",
        "mean perimeter": r"mean\s*perimeter[:\s]*([\d.]+)",
        "mean area": r"mean\s*area[:\s]*([\d.]+)",
        "mean smoothness": r"mean\s*smoothness[:\s]*([\d.]+)",
        "mean compactness": r"mean\s*compactness[:\s]*([\d.]+)",
        "mean concavity": r"mean\s*concavity[:\s]*([\d.]+)",
        "mean concave points": r"mean\s*concave\s*points[:\s]*([\d.]+)",
        "mean symmetry": r"mean\s*symmetry[:\s]*([\d.]+)",
        "mean fractal dimension": r"mean\s*fractal\s*dimension[:\s]*([\d.]+)",
        "radius error": r"radius\s*error[:\s]*([\d.]+)",
        "texture error": r"texture\s*error[:\s]*([\d.]+)",
        "perimeter error": r"perimeter\s*error[:\s]*([\d.]+)",
        "area error": r"area\s*error[:\s]*([\d.]+)",
        "smoothness error": r"smoothness\s*error[:\s]*([\d.]+)",
        "compactness error": r"compactness\s*error[:\s]*([\d.]+)",
        "concavity error": r"concavity\s*error[:\s]*([\d.]+)",
        "concave points error": r"concave\s*points\s*error[:\s]*([\d.]+)",
        "symmetry error": r"symmetry\s*error[:\s]*([\d.]+)",
        "fractal dimension error": r"fractal\s*dimension\s*error[:\s]*([\d.]+)",
        "worst radius": r"worst\s*radius[:\s]*([\d.]+)",
        "worst texture": r"worst\s*texture[:\s]*([\d.]+)",
        "worst perimeter": r"worst\s*perimeter[:\s]*([\d.]+)",
        "worst area": r"worst\s*area[:\s]*([\d.]+)",
        "worst smoothness": r"worst\s*smoothness[:\s]*([\d.]+)",
        "worst compactness": r"worst\s*compactness[:\s]*([\d.]+)",
        "worst concavity": r"worst\s*concavity[:\s]*([\d.]+)",
        "worst concave points": r"worst\s*concave\s*points[:\s]*([\d.]+)",
        "worst symmetry": r"worst\s*symmetry[:\s]*([\d.]+)",
        "worst fractal dimension": r"worst\s*fractal\s*dimension[:\s]*([\d.]+)",
    }

    extracted = {}
    for key, pattern in patterns.items():
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            extracted[key] = match.groups()[-1]
    return extracted
