import pdfplumber
import spacy
import re

nlp = spacy.load("en_core_web_sm")

SKILLS_LIST = [
    "python", "java", "javascript", "html", "css", "sql", "mysql",
    "postgresql", "mongodb", "flask", "django", "fastapi", "react",
    "nodejs", "git", "github", "docker", "machine learning", "deep learning",
    "data analysis", "numpy", "pandas", "tensorflow", "keras", "c", "c++"
]

def extract_text_from_pdf(pdf_path):
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text

def extract_email(text):
    match = re.findall(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+", text)
    return match[0] if match else "Not found"

def extract_phone(text):
    match = re.findall(r"[\+\(]?[1-9][0-9 .\-\(\)]{8,}[0-9]", text)
    return match[0] if match else "Not found"

def extract_name(text):
    doc = nlp(text[:500])
    for ent in doc.ents:
        if ent.label_ == "PERSON":
            return ent.text
    return "Not found"

def extract_skills(text):
    text_lower = text.lower()
    found = [skill for skill in SKILLS_LIST if skill in text_lower]
    return found if found else ["No skills found"]

def extract_education(text):
    keywords = ["b.tech", "btech", "b.sc", "m.tech", "mtech", "mba",
                "bachelor", "master", "degree", "university", "college", "12th", "10th"]
    lines = text.lower().split("\n")
    edu = [line.strip() for line in lines if any(k in line for k in keywords)]
    return edu[:3] if edu else ["Not found"]

def parse_resume(pdf_path):
    text = extract_text_from_pdf(pdf_path)
    return {
        "name": extract_name(text),
        "email": extract_email(text),
        "phone": extract_phone(text),
        "skills": extract_skills(text),
        "education": extract_education(text)
    }