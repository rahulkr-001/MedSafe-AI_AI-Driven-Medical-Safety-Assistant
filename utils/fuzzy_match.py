# fuzzy_match.py

from rapidfuzz import process, fuzz
from database.med_db import MED_DB


# Used by interaction checker
def find_medicine(name):

    if not name:
        return None

    name = name.lower().strip()

    medicine_names = list(MED_DB.keys())

    match = process.extractOne(name, medicine_names)

    if match and match[1] > 85:
        return match[0]

    return None


# Used by OCR prescription detection
def detect_medicines_from_text(text):

    if not text:
        return []

    detected = []
    seen = set()

    words = text.lower().split()

    for word in words:

        match = process.extractOne(word, MED_DB.keys())

        if match and match[1] > 85:

            med_name = match[0]

            if med_name not in seen:

                info = MED_DB[med_name]

                detected.append({
                    "medicine": med_name,
                    "salt": info.get("salt"),
                    "ussage": info.get("description"),
                    "Confidence": match[1]
                })

                seen.add(med_name)

    return detected