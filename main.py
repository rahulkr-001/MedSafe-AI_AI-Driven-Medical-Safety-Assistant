
import streamlit as st

from modules.interaction_checker import check_interactions
from modules.prescription_ocr import extract_text
from modules.symptom_solver import symptom_advice
from modules.side_effect_monitor import analyze_side_effect
from modules.risk_predictor import risk_score
from utils.ai_helper import ai_explanation
from utils.fuzzy_match import detect_medicines_from_text

st.title("MedSafe AI - Healthcare Safety Assistant")

tabs = st.tabs([
"Medicine Interaction Checker",
"Prescription OCR",
"Symptom Solver",
"Side Effect Monitor",
"Emergency Risk Predictor"
])

from database.med_db import MED_DB

with tabs[0]:

    st.header("Medicine Interaction Checker")

    medicine_names = list(MED_DB.keys())

    selected_meds = st.multiselect(
        "Search and select medicines",
        options=medicine_names
    )

    if st.button("Check Interaction"):

        detected, warnings = check_interactions(selected_meds)

        st.write("Detected Medicines:", detected)

        if warnings:
            for w in warnings:
                st.error(w)
        else:
            st.success("No interaction detected")

with tabs[1]:

    st.header("Prescription OCR")

    file = st.file_uploader("Upload Prescription Image")

    if file:

        raw = extract_text(file)

        medicines = detect_medicines_from_text(raw)

        st.subheader("Detected Medicines")

        if medicines:

            for med in medicines:

                st.success(f"{med['medicine']}")

                st.write("Salt:", med["salt"])
                st.write("Usage:", med["ussage"])
                st.write("Confidence:", med.get("confidence", "N/A"))
                st.write("---")

        else:
            st.warning("No medicine detected from prescription")

with tabs[2]:

    st.header("Symptom & Doubt Solver")

    symptom = st.text_area("Describe symptom")

    if st.button("Get Advice"):

        advice = symptom_advice(symptom)

        ai = ai_explanation(f"Explain this health advice simply: {advice}")

        st.info(ai)

with tabs[3]:

    age = st.number_input("Age")

    gender = st.selectbox("Gender", ["Male", "Female"])

    medicine = st.text_input("Medicine taken")

    symptom = st.text_area("Side effect experienced")

    if st.button("Analyze"):

        result = analyze_side_effect(age, gender, medicine, symptom)

        st.write(result)

with tabs[4]:

    symptoms = st.text_area("Enter symptoms")

    if st.button("Predict Risk"):

        result = risk_score(symptoms)

        st.error(result)
st.warning(
"""
⚠ Medical Disclaimer:
MedSafe AI provides educational safety insights only.
It does not replace professional medical advice.
Always consult a qualified healthcare provider.
"""
)