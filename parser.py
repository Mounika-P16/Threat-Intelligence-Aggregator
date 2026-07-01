import csv
import json
import re
import openpyxl
import pdfplumber
from docx import Document


# IOC Patterns
IP_PATTERN = r"\b(?:\d{1,3}\.){3}\d{1,3}\b"
DOMAIN_PATTERN = r"\b(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}\b"
URL_PATTERN = r"https?://[^\s]+"
EMAIL_PATTERN = r"\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b"
HASH_PATTERN = r"\b[a-fA-F0-9]{32,64}\b"


def extract_iocs(text):
    indicators = []

    indicators.extend(re.findall(IP_PATTERN, text))
    indicators.extend(re.findall(URL_PATTERN, text))
    indicators.extend(re.findall(EMAIL_PATTERN, text))
    indicators.extend(re.findall(HASH_PATTERN, text))

    for domain in re.findall(DOMAIN_PATTERN, text):
        if domain not in indicators:
            indicators.append(domain)

    return indicators


def parse_file(filepath):

    indicators = []

    # CSV
    if filepath.endswith(".csv"):

        with open(filepath, "r", encoding="utf-8") as file:

            reader = csv.reader(file)

            for row in reader:

                text = " ".join(str(cell) for cell in row)

                indicators.extend(extract_iocs(text))

    # TXT
    elif filepath.endswith(".txt"):

        with open(filepath, "r", encoding="utf-8") as file:

            text = file.read()

            indicators.extend(extract_iocs(text))

    # JSON
    elif filepath.endswith(".json"):

        with open(filepath, "r", encoding="utf-8") as file:

            data = json.load(file)

            text = json.dumps(data)

            indicators.extend(extract_iocs(text))

    # Excel
    elif filepath.endswith(".xlsx"):

        workbook = openpyxl.load_workbook(filepath)

        sheet = workbook.active

        for row in sheet.iter_rows(values_only=True):

            text = " ".join(str(cell) for cell in row if cell is not None)

            indicators.extend(extract_iocs(text))

    # Word
    elif filepath.endswith(".docx"):

        document = Document(filepath)

        text = ""

        for para in document.paragraphs:
            text += para.text + "\n"

        indicators.extend(extract_iocs(text))

    # PDF
    elif filepath.endswith(".pdf"):

        text = ""

        with pdfplumber.open(filepath) as pdf:

            for page in pdf.pages:

                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

        indicators.extend(extract_iocs(text))

    return indicators