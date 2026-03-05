def risk_score(symptoms):

    risk_score = 0
    reasons = []

    symptoms = [s.strip().lower() for s in symptoms.split(",")]

    # -------------------------
    # HIGH RISK SYMPTOMS
    # -------------------------

    high_risk_symptoms = [
        "chest pain",
        "difficulty breathing",
        "severe bleeding",
        "loss of consciousness",
        "seizure",
        "stroke",
        "slurred speech",
        "sudden weakness",
        "anaphylaxis",
        "severe allergic reaction",
        "vomiting blood",
        "coughing blood",
        "blood in vomit",
        "severe burns",
        "poisoning",
        "drug overdose",
        "severe dehydration",
        "blue lips",
        "blue face",
        "head injury"
    ]

    # -------------------------
    # MODERATE RISK
    # -------------------------

    moderate_symptoms = [
        "high fever",
        "persistent vomiting",
        "severe headache",
        "blood in stool",
        "extreme weakness",
        "persistent diarrhea",
        "abdominal pain",
        "stomach pain",
        "difficulty swallowing",
        "severe dizziness",
        "rapid heartbeat",
        "irregular heartbeat",
        "chest tightness",
        "shortness of breath",
        "persistent cough",
        "yellow skin",
        "yellow eyes",
        "vision problems",
        "confusion",
        "memory loss",
        "fatigue",
        "swelling of legs",
        "swelling of face"
    ]

    # -------------------------
    # MILD SYMPTOMS
    # -------------------------

    mild_symptoms = [
        "fever",
        "headache",
        "runny nose",
        "sore throat",
        "cough",
        "sneezing",
        "body pain",
        "nausea",
        "loss of appetite",
        "tiredness",
        "dizziness",
        "indigestion",
        "gas",
        "acidity",
        "rash",
        "itching",
        "allergy",
        "cold",
        "flu"
    ]

    # -------------------------
    # SCORING
    # -------------------------

    for s in symptoms:

        if s in high_risk_symptoms:
            risk_score += 80
            reasons.append(f"High-risk symptom detected: {s}")

        elif s in moderate_symptoms:
            risk_score += 40
            reasons.append(f"Moderate symptom detected: {s}")

        elif s in mild_symptoms:
            risk_score += 10
            reasons.append(f"Mild symptom detected: {s}")

    # -------------------------
    # RISK LEVEL
    # -------------------------

    if risk_score >= 80:
        level = "HIGH RISK ⚠"
        advice = "Seek immediate medical attention."

    elif risk_score >= 40:
        level = "MODERATE RISK ⚠"
        advice = "Consult a doctor if symptoms persist."

    else:
        level = "LOW RISK ✓"
        advice = "Symptoms appear mild. Monitor your condition."

    result = f"""
Risk Level: {level}

Risk Score: {risk_score}

Reasons:
{chr(10).join(reasons)}

Advice:
{advice}
"""

    return result