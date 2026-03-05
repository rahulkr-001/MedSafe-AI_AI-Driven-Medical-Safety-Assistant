def analyze_side_effect(age, gender, medicine, symptom):

    # Medicine side-effect database
    medicine_db = {
        "paracetamol": {
            "common": ["nausea", "vomiting", "stomach pain"],
            "rare": ["liver damage", "skin rash"]
        },
        "ibuprofen": {
            "common": ["stomach pain", "heartburn", "nausea", "dizziness"],
            "rare": ["ulcer", "kidney issues"]
        },
        "amoxicillin": {
            "common": ["diarrhea", "nausea", "skin rash"],
            "rare": ["allergic reaction", "breathing difficulty"]
        },
        "cetirizine": {
            "common": ["drowsiness", "dry mouth", "fatigue"],
            "rare": ["rapid heartbeat"]
        }
    }

    medicine = medicine.lower()
    symptom = symptom.lower()

    if medicine in medicine_db:
        common_effects = ", ".join(medicine_db[medicine]["common"])
        rare_effects = ", ".join(medicine_db[medicine]["rare"])
    else:
        common_effects = "No specific data available"
        rare_effects = "No specific data available"

    # severity detection
    severe_symptoms = ["chest pain", "breathing difficulty", "seizure", "severe rash"]

    if symptom in severe_symptoms:
        severity = "HIGH"
        advice = "Seek immediate medical attention."
    elif symptom in common_effects:
        severity = "LOW"
        advice = "Common side effect. Monitor symptoms."
    else:
        severity = "MODERATE"
        advice = "Monitor symptoms and consult a doctor if it worsens."

    response = f"""
================ MEDSAFE AI SIDE EFFECT REPORT ================

Patient Information
------------------------------------------------
Age: {age}
Gender: {gender}

Medication Information
------------------------------------------------
Medicine Taken: {medicine.title()}

Reported Symptom
------------------------------------------------
{symptom}

Known Side Effects of {medicine.title()}
------------------------------------------------
Common Effects:
{common_effects}

Rare but Serious Effects:
{rare_effects}

Risk Assessment
------------------------------------------------
Detected Severity Level: {severity}

Possible Explanation
------------------------------------------------
The reported symptom may occur due to individual sensitivity,
dosage differences, metabolism variation, or interaction with
other substances.

Recommended Action
------------------------------------------------
{advice}

Precautions
------------------------------------------------
• Maintain hydration
• Avoid self-medication
• Follow prescribed dosage
• Monitor symptoms for 24–48 hours

Medical Disclaimer
------------------------------------------------
This information is for educational purposes only and should
not replace professional medical advice.

================================================
"""

    return response