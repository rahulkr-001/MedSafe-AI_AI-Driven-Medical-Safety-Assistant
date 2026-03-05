def symptom_advice(symptom):

    symptom = symptom.lower()

    # Fever related
    if "high fever" in symptom:
        return "High fever may indicate infection. Drink plenty of fluids, rest, and monitor temperature regularly. If the fever exceeds 102°F (39°C) or lasts more than two days, consult a healthcare professional."

    if "fever" in symptom:
        return "Fever usually occurs when the body is fighting an infection. Stay hydrated, get adequate rest, and monitor your temperature. Seek medical help if fever persists for more than 2–3 days."

    if "chills" in symptom:
        return "Chills often occur with fever or infections. Keep your body warm, drink warm fluids, and rest. Monitor if chills occur repeatedly with high fever."

    # Head related
    if "migraine" in symptom:
        return "Migraine headaches are often triggered by stress, bright lights, or lack of sleep. Rest in a dark and quiet room, stay hydrated, and avoid triggers."

    if "headache" in symptom:
        return "Headaches may be caused by dehydration, stress, or fatigue. Drink water, rest in a quiet environment, and reduce screen time."

    if "dizziness" in symptom:
        return "Dizziness can occur due to dehydration, low blood pressure, or fatigue. Sit or lie down immediately, drink water, and avoid sudden movements."

    if "vertigo" in symptom:
        return "Vertigo causes a spinning sensation. Avoid sudden head movements, sit or lie down until the feeling passes, and consult a doctor if it occurs frequently."

    # Respiratory symptoms
    if "shortness of breath" in symptom:
        return "Shortness of breath may indicate respiratory or heart problems. Sit upright, try slow breathing, and seek medical attention if symptoms persist or worsen."

    if "breathing difficulty" in symptom:
        return "Difficulty breathing may be serious. Try to remain calm, sit upright, and seek immediate medical attention if breathing becomes worse."

    if "dry cough" in symptom:
        return "Dry cough can occur due to throat irritation or viral infection. Drink warm liquids, use honey or throat lozenges, and avoid cold drinks."

    if "cough" in symptom:
        return "Cough helps clear the respiratory tract. Drink warm water, honey, and herbal tea. If cough persists more than a week or produces blood, consult a doctor."

    if "wheezing" in symptom:
        return "Wheezing may indicate airway narrowing often related to asthma or allergies. Avoid allergens and seek medical advice if wheezing persists."

    # Nose & throat
    if "sore throat" in symptom:
        return "Sore throat is commonly caused by infections or irritation. Gargle with warm salt water, drink warm fluids, and rest your voice."

    if "runny nose" in symptom:
        return "Runny nose often occurs with colds or allergies. Stay hydrated, rest, and avoid cold exposure."

    if "nasal congestion" in symptom:
        return "Nasal congestion may be relieved with steam inhalation, hydration, and rest."

    if "sneezing" in symptom:
        return "Sneezing is commonly triggered by allergens or colds. Avoid allergens and maintain good hygiene."

    # Stomach related
    if "stomach pain" in symptom:
        return "Stomach pain may occur due to indigestion, infection, or diet. Avoid spicy or oily food and rest."

    if "abdominal pain" in symptom:
        return "Abdominal pain can have many causes including digestion problems. Rest, drink fluids, and seek medical advice if pain becomes severe."

    if "nausea" in symptom:
        return "Nausea may occur due to digestion issues or infections. Try small sips of water or ginger tea and avoid heavy meals."

    if "vomiting" in symptom:
        return "Vomiting can lead to dehydration. Drink small amounts of water frequently and rest."

    if "diarrhea" in symptom:
        return "Diarrhea may cause dehydration. Drink ORS solution, maintain hydration, and avoid oily food."

    if "constipation" in symptom:
        return "Constipation may occur due to low fiber intake. Drink plenty of water and increase fiber-rich foods."

    # Skin
    if "rash" in symptom:
        return "Skin rashes may result from allergies or irritation. Keep the area clean and avoid scratching."

    if "itching" in symptom:
        return "Itching may occur due to allergies or dry skin. Apply soothing lotion and avoid irritants."

    if "burn" in symptom:
        return "Burns should be cooled immediately with running water. Seek medical help if the burn is severe."

    # Muscle and joints
    if "back pain" in symptom:
        return "Back pain can result from poor posture or strain. Maintain good posture, rest, and apply warm compress."

    if "joint pain" in symptom:
        return "Joint pain may occur due to inflammation or overuse. Rest the joint and apply ice or warm compress."

    if "muscle pain" in symptom:
        return "Muscle pain often occurs after exertion. Gentle stretching, hydration, and rest can help recovery."

    if "leg cramps" in symptom:
        return "Leg cramps may be caused by dehydration or electrolyte imbalance. Stretch the muscle and drink water."

    # Eye symptoms
    if "eye pain" in symptom:
        return "Eye pain may occur due to strain or infection. Avoid rubbing the eyes and rest them."

    if "red eyes" in symptom:
        return "Red eyes may occur due to irritation or infection. Rest your eyes and reduce screen exposure."

    if "blurred vision" in symptom:
        return "Blurred vision may occur due to eye strain or vision issues. Rest your eyes and consult an eye specialist if persistent."

    # Ear symptoms
    if "ear pain" in symptom:
        return "Ear pain may indicate infection or blockage. Apply warm compress and seek medical advice if persistent."

    if "hearing loss" in symptom:
        return "Hearing loss may indicate ear blockage or infection. Consult an ENT specialist."

    # Heart related
    if "chest pain" in symptom:
        return "Chest pain can be serious and may indicate heart problems. Seek immediate medical attention."

    if "palpitations" in symptom:
        return "Palpitations may occur due to stress or caffeine. Rest and monitor your heart rate."

    if "rapid heartbeat" in symptom:
        return "Rapid heartbeat may occur due to stress or dehydration. Sit down and drink water."

    # Mental health
    if "anxiety" in symptom:
        return "Anxiety may cause restlessness and worry. Practice deep breathing and relaxation techniques."

    if "stress" in symptom:
        return "Stress can affect both physical and mental health. Take breaks, exercise, and practice relaxation."

    if "insomnia" in symptom:
        return "Insomnia may occur due to stress or irregular sleep habits. Maintain a consistent sleep schedule."

    return "Your symptom may require monitoring. Maintain hydration, get rest, and consult a healthcare professional if symptoms persist or worsen."