import re
import spacy
import PyPDF2

nlp = spacy.load("en_core_web_sm")

SKILLS_DB = [
    "python",
    "java",
    "machine learning",
    "deep learning",
    "html",
    "css",
    "javascript",
    "flask",
    "django",
    "sql",
    "data analysis",
    "c++"
]

def extract_text_from_pdf(pdf_path):

    text = ""

    with open(pdf_path, 'rb') as file:
        reader = PyPDF2.PdfReader(file)

        for page in reader.pages:
            text += page.extract_text()

    return text

def extract_name(text):

    lines = text.split('\n')

    ignore_words = [
        'university',
        'college',
        'institute',
        'email',
        'phone',
        'resume',
        'java',
        'python',
        'developer',
        'engineer',
        'machine learning',
        'dehradun',
        'address',
        'skills'
    ]

    for line in lines:

        line = line.strip()

        if len(line) == 0:
            continue

        # Skip long lines
        if len(line.split()) > 4:
            continue

        # Ignore unwanted words
        if any(word in line.lower() for word in ignore_words):
            continue

        # Name should contain only alphabets and spaces
        if all(part.replace('.', '').isalpha() for part in line.split()):

            # Usually names have 2 or 3 words
            if 1 < len(line.split()) <= 3:
                return line.title()

    return "Not Found"

def extract_email(text):

    pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    match = re.findall(pattern, text)

    return match[0] if match else "Not Found"

def extract_phone(text):

    pattern = r'\+?\d[\d -]{8,12}\d'
    match = re.findall(pattern, text)

    return match[0] if match else "Not Found"

def extract_skills(text):

    found_skills = []

    text = text.lower()

    for skill in SKILLS_DB:
        if skill.lower() in text:
            found_skills.append(skill)

    return found_skills

def extract_education(text):

    education_keywords = [
        "B.Tech",
        "M.Tech",
        "Bachelor of Technology",
        "Master of Technology",
        "BCA",
        "MCA",
        "BE"
    ]

    found = []

    lines = text.split('\n')

    for line in lines:

        for edu in education_keywords:

            if edu.lower() in line.lower():

                found.append(edu)

    return list(set(found))

def extract_information(text):

    data = {
        "Name": extract_name(text),
        "Email": extract_email(text),
        "Phone": extract_phone(text),
        "Skills": extract_skills(text),
        "Education": extract_education(text)
    }

    return data