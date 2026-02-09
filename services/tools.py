from agents import function_tool

@function_tool
def suggest_diagnostics(symptoms: str) -> str:
    diagnostics = {"fever": "Consider influenza, COVID-19, or bacterial infections.", "headache": "Consider migraine, tension headache, dehydration.", "chest pain": "Consider ECG, chest X-ray.", "fatigue": "Consider thyroid, anemia, sleep studies.", "joint pain": "Consider rheumatoid factor, imaging."}
    for key in diagnostics:
        if key in symptoms.lower():
            return diagnostics[key]
    return "No specific diagnostics found. Recommend further evaluation."

@function_tool
def suggest_drug_alternatives(drug_name: str) -> str:
    alternatives = {"ibuprofen": "acetaminophen, naproxen", "amoxicillin": "cephalexin, doxycycline", "metformin": "glyburide, pioglitazone", "omeprazole": "pantoprazole, esomeprazole"}
    return alternatives.get(drug_name.lower(), "No alternatives found. Consult a pharmacist.")

@function_tool
def wellness_advice(goal: str) -> str:
    advice = {"weight loss": "Calorie deficit, balanced diet, exercise.", "stress relief": "Mindfulness, yoga, 7-9 hours sleep.", "heart health": "Mediterranean diet, 150 min exercise weekly."}
    return advice.get(goal.lower(), "Balanced diet, regular activity, stay hydrated.")
