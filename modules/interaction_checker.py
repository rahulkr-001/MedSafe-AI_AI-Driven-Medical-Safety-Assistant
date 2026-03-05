from database.med_db import MED_DB
from utils.fuzzy_match import find_medicine


def check_interactions(medicine_list):

    detected = []
    warnings = []

    # detect medicines
    for med in medicine_list:

        match = find_medicine(med)

        if match:
            detected.append(match)

    detected = list(set(detected))

    # pairwise interaction check
    for i in range(len(detected)):
        for j in range(i+1, len(detected)):

            med1 = detected[i]
            med2 = detected[j]

            salt1 = MED_DB[med1]["salt"].lower()
            salt2 = MED_DB[med2]["salt"].lower()

            interactions1 = [x.lower() for x in MED_DB[med1]["interactions"]]
            interactions2 = [x.lower() for x in MED_DB[med2]["interactions"]]

            if salt2 in interactions1:
                warnings.append(f"{med1} may interact with {med2}")

            elif salt1 in interactions2:
                warnings.append(f"{med2} may interact with {med1}")

    # DUPLICATE SALT DETECTION (ADD THIS PART)
    salt_counts = {}

    for med in detected:

        salts = MED_DB[med]["salt"].lower().split("+")

        for s in salts:
            s = s.strip()
            salt_counts[s] = salt_counts.get(s, 0) + 1

    for salt, count in salt_counts.items():
        if count > 1:
            warnings.append(f"Duplicate ingredient detected: {salt}")

    return detected, warnings