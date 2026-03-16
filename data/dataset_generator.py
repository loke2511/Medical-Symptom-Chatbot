"""
Disease-Symptom Dataset Generator — 15 diseases with DISTINCT symptom profiles
Each disease has unique distinguishing symptoms to prevent model bias
"""
import pandas as pd
import numpy as np
import os

# Complete symptom list
ALL_SYMPTOMS = [
    'itching', 'skin_rash', 'nodal_skin_eruptions', 'continuous_sneezing', 'shivering',
    'chills', 'joint_pain', 'stomach_pain', 'acidity', 'ulcers_on_tongue', 'muscle_wasting',
    'vomiting', 'burning_micturition', 'spotting_urination', 'fatigue', 'weight_gain',
    'anxiety', 'cold_hands_and_feets', 'mood_swings', 'weight_loss', 'restlessness',
    'lethargy', 'patches_in_throat', 'irregular_sugar_level', 'cough', 'high_fever',
    'sunken_eyes', 'breathlessness', 'sweating', 'dehydration', 'indigestion', 'headache',
    'yellowish_skin', 'dark_urine', 'nausea', 'loss_of_appetite', 'pain_behind_the_eyes',
    'back_pain', 'constipation', 'abdominal_pain', 'diarrhoea', 'mild_fever', 'yellow_urine',
    'yellowing_of_eyes', 'acute_liver_failure', 'fluid_overload', 'swelling_of_stomach',
    'swelled_lymph_nodes', 'malaise', 'blurred_and_distorted_vision', 'phlegm',
    'throat_irritation', 'redness_of_eyes', 'sinus_pressure', 'runny_nose', 'congestion',
    'chest_pain', 'weakness_in_limbs', 'fast_heart_rate', 'pain_during_bowel_motions',
    'pain_in_anal_region', 'bloody_stool', 'irritation_in_anus', 'neck_stiffness',
    'word_blindness', 'inability_to_speak', 'altered_sensorium', 'red_spots_over_body',
    'belly_pain', 'abnormal_menstruation', 'dischromic_patches', 'watering_from_eyes',
    'increased_appetite', 'polyuria', 'family_history', 'mucoid_sputum', 'rusty_sputum',
    'lack_of_concentration', 'visual_disturbances', 'receiving_blood_transfusion',
    'receiving_unsterile_injections', 'coma', 'stomach_bleeding', 'distention_of_abdomen',
    'history_of_alcohol_consumption', 'blood_in_sputum', 'prominent_veins_on_calf',
    'palpitations', 'painful_walking', 'pus_filled_pimples', 'blackheads', 'scurring',
    'skin_peeling', 'silver_like_dusting', 'small_dents_in_nails', 'inflammatory_nails',
    'blister', 'red_sore_around_nose', 'yellow_crust_ooze', 'neck_pain', 'dizziness',
    'loss_of_balance', 'toxic_look_(typhos)', 'depression', 'irritability', 'muscle_pain',
    'internal_itching', 'knee_pain', 'hip_joint_pain', 'swelling_joints',
    'movement_stiffness', 'spinning_movements', 'unsteadiness', 'bladder_discomfort',
    'foul_smell_of_urine', 'continuous_feel_of_urine', 'passage_of_gases', 'cramps',
    'bruising', 'obesity', 'swollen_legs', 'swollen_blood_vessels', 'puffy_face_and_eyes',
    'enlarged_thyroid', 'brittle_nails', 'swollen_extremeties', 'excessive_hunger',
    'extra_marital_contacts', 'drying_and_tingling_lips', 'slurred_speech',
    'muscle_weakness', 'stiff_neck', 'swelling_joints', 'movement_stiffness',
    'spinning_movements', 'loss_of_smell', 'bladder_discomfort', 'foul_smell_of_urine',
    'continuous_feel_of_urine', 'passage_of_gases', 'internal_itching',
    'toxic_look_(typhos)', 'depression', 'irritability', 'muscle_pain',
    'red_spots_over_body', 'belly_pain'
]

# Remove duplicates preserving order
seen = set()
SYMPTOMS = []
for s in ALL_SYMPTOMS:
    if s not in seen:
        seen.add(s)
        SYMPTOMS.append(s)

# ── 15 Diseases with carefully DISTINCT symptom profiles ──────────────────
# Key principle: each disease must have primary symptoms NOT shared by others
# Common symptoms (fatigue, nausea) are secondary and shouldn't dominate alone
DISEASE_SYMPTOMS = {
    # ─ PRIMARY unique symptoms first, then secondary ─
    'Diabetes': {
        'primary':   ['polyuria', 'irregular_sugar_level', 'blurred_and_distorted_vision',
                      'excessive_hunger', 'increased_appetite'],
        'secondary': ['fatigue', 'weight_loss', 'restlessness']
    },
    'Heart Disease': {
        'primary':   ['chest_pain', 'palpitations', 'fast_heart_rate', 'breathlessness'],
        'secondary': ['anxiety', 'sweating', 'fatigue', 'vomiting']
    },
    'Kidney Disease': {
        'primary':   ['burning_micturition', 'spotting_urination', 'fluid_overload',
                      'swelling_of_stomach', 'foul_smell_of_urine', 'continuous_feel_of_urine'],
        'secondary': ['fatigue', 'loss_of_appetite', 'nausea', 'dark_urine']
    },
    'Liver Disease': {
        'primary':   ['yellowish_skin', 'yellowing_of_eyes', 'dark_urine', 'acute_liver_failure',
                      'stomach_bleeding', 'distention_of_abdomen'],
        'secondary': ['abdominal_pain', 'fatigue', 'nausea', 'itching', 'malaise']
    },
    'Stroke': {
        'primary':   ['weakness_in_limbs', 'inability_to_speak', 'altered_sensorium',
                      'word_blindness', 'loss_of_balance'],
        'secondary': ['headache', 'vomiting', 'dizziness']
    },
    'Breast Cancer': {
        'primary':   ['swelled_lymph_nodes', 'skin_rash', 'nodal_skin_eruptions', 'dischromic_patches'],
        'secondary': ['fatigue', 'weight_loss', 'loss_of_appetite', 'restlessness', 'anxiety']
    },
    'Lung Cancer': {
        'primary':   ['blood_in_sputum', 'rusty_sputum', 'mucoid_sputum', 'cough', 'breathlessness'],
        'secondary': ['chest_pain', 'weight_loss', 'fatigue', 'loss_of_appetite']
    },
    'Malaria': {
        'primary':   ['high_fever', 'chills', 'shivering', 'sweating', 'muscle_pain'],
        'secondary': ['headache', 'nausea', 'vomiting', 'diarrhoea']
    },
    'Dengue': {
        'primary':   ['pain_behind_the_eyes', 'red_spots_over_body', 'joint_pain',
                      'skin_rash', 'high_fever'],
        'secondary': ['chills', 'fatigue', 'headache', 'nausea', 'loss_of_appetite', 'back_pain']
    },
    'Typhoid': {
        'primary':   ['toxic_look_(typhos)', 'belly_pain', 'constipation', 'high_fever'],
        'secondary': ['chills', 'vomiting', 'fatigue', 'headache', 'nausea', 'abdominal_pain']
    },
    'Hepatitis': {
        'primary':   ['yellowish_skin', 'yellowing_of_eyes', 'dark_urine', 'yellow_urine',
                      'acute_liver_failure', 'abdominal_pain'],
        'secondary': ['joint_pain', 'vomiting', 'nausea', 'loss_of_appetite', 'mild_fever',
                      'malaise', 'muscle_pain', 'fatigue', 'lethargy']
    },
    'Pneumonia': {
        'primary':   ['rusty_sputum', 'phlegm', 'fast_heart_rate', 'breathlessness', 'cough'],
        'secondary': ['chills', 'high_fever', 'sweating', 'chest_pain', 'fatigue', 'malaise']
    },
    'Hypertension': {
        'primary':   ['lack_of_concentration', 'loss_of_balance', 'dizziness'],
        'secondary': ['headache', 'chest_pain']
    },
    'Tuberculosis': {
        'primary':   ['blood_in_sputum', 'phlegm', 'sweating', 'weight_loss', 'cough',
                      'swelled_lymph_nodes'],
        'secondary': ['chills', 'fatigue', 'high_fever', 'breathlessness', 'loss_of_appetite',
                      'mild_fever', 'malaise', 'chest_pain']
    },
    "Parkinson's Disease": {
        'primary':   ['movement_stiffness', 'slurred_speech', 'spinning_movements',
                      'muscle_weakness', 'loss_of_balance'],
        'secondary': ['depression', 'restlessness', 'fatigue', 'anxiety', 'altered_sensorium']
    },
}

# ── Flat list for compatibility ────────────────────────────────────────────
DISEASE_SYMPTOMS_FLAT = {
    disease: data['primary'] + data['secondary']
    for disease, data in DISEASE_SYMPTOMS.items()
}

# Disease precautions
DISEASE_PRECAUTIONS = {
    'Diabetes': ['Monitor blood sugar regularly', 'Follow diabetic diet', 'Exercise regularly', 'Take prescribed insulin/medication'],
    'Heart Disease': ['EMERGENCY if severe chest pain — call ambulance', 'Take prescribed heart medication', 'Avoid smoking and alcohol', 'Low-fat low-sodium diet and exercise'],
    'Kidney Disease': ['Drink plenty of water', 'Follow low-protein diet', 'Monitor blood pressure', 'Avoid NSAIDs and nephrotoxic drugs'],
    'Liver Disease': ['Avoid alcohol completely', 'Rest and stay hydrated', 'Low-fat diet', 'Regular liver function tests'],
    'Stroke': ['EMERGENCY — Call ambulance immediately', 'Do not give food or water', 'Keep patient calm and still', 'Rehabilitation therapy after treatment'],
    'Breast Cancer': ['Monthly self-examination', 'Annual mammogram screening', 'Consult oncologist immediately', 'Maintain healthy weight and lifestyle'],
    'Lung Cancer': ['Stop smoking immediately', 'Consult oncologist', 'Avoid secondhand smoke', 'Regular chest imaging'],
    'Malaria': ['Take prescribed antimalarials', 'Use mosquito nets and repellent', 'Remove standing water near home', 'Seek medical help immediately'],
    'Dengue': ['Stay well hydrated with fluids', 'Rest completely', 'Use paracetamol only — avoid aspirin', 'Monitor platelet count daily'],
    'Typhoid': ['Complete the antibiotic course', 'Drink only boiled or bottled water', 'Eat easily digestible food', 'Complete bed rest'],
    'Hepatitis': ['Avoid alcohol completely', 'Rest and high-carbohydrate diet', 'Antiviral medication if prescribed', 'Regular liver monitoring'],
    'Pneumonia': ['Complete the full antibiotic course', 'Rest and stay hydrated', 'Steam inhalation therapy', 'Follow-up chest X-ray required'],
    'Hypertension': ['Reduce salt intake', 'Exercise regularly (30 min/day)', 'Manage stress', 'Take prescribed blood pressure medication'],
    'Tuberculosis': ['Take full 6-month antibiotic course', 'Cover mouth while coughing', 'Good room ventilation', 'Isolation during infectious period'],
    "Parkinson's Disease": ['Take prescribed dopamine medication', 'Physical and occupational therapy', 'Fall prevention measures', 'Regular neurologist follow-up'],
}

# Disease descriptions
DISEASE_DESCRIPTIONS = {
    'Diabetes': 'A metabolic disease causing high blood sugar due to insufficient insulin production or resistance.',
    'Heart Disease': 'A group of conditions affecting heart function, including coronary artery disease and heart failure.',
    'Kidney Disease': 'Gradual loss of kidney function affecting the body\'s ability to filter waste and excess fluids.',
    'Liver Disease': 'Damage or inflammation of the liver affecting its ability to detoxify blood and produce proteins.',
    'Stroke': 'EMERGENCY: Disruption of blood supply to the brain. Every minute counts!',
    'Breast Cancer': 'Cancer that forms in the cells of the breast, more common in women.',
    'Lung Cancer': 'Cancer originating in the lungs, often linked to smoking and air pollution.',
    'Malaria': 'A mosquito-borne disease caused by Plasmodium parasites infecting red blood cells.',
    'Dengue': 'A mosquito-borne viral disease causing severe flu-like illness and potential hemorrhagic fever.',
    'Typhoid': 'A bacterial infection caused by Salmonella typhi, spread through contaminated food and water.',
    'Hepatitis': 'Liver inflammation caused by viral infection (A, B, C, D, or E), alcohol, or toxins.',
    'Pneumonia': 'Lung infection causing air sacs to fill with fluid or pus, making breathing difficult.',
    'Hypertension': 'Persistently elevated blood pressure, increasing risk of heart disease and stroke.',
    'Tuberculosis': 'A serious contagious bacterial infection primarily affecting the lungs.',
    "Parkinson's Disease": 'A progressive neurological disorder affecting movement, muscle control, and balance.',
}


def generate_training_data(samples_per_disease=500):
    """
    Generate synthetic training data with DISTINCT disease profiles.
    Primary symptoms always present (90%+ probability).
    Secondary symptoms present ~50% of the time.
    Noise symptoms are minimal (0-2 per sample).
    """
    rows = []
    np.random.seed(42)

    for disease, data in DISEASE_SYMPTOMS.items():
        primary   = [s for s in data['primary']   if s in SYMPTOMS]
        secondary = [s for s in data['secondary'] if s in SYMPTOMS]

        for _ in range(samples_per_disease):
            row = {s: 0 for s in SYMPTOMS}

            # Primary symptoms: 90% chance each
            for s in primary:
                if np.random.random() > 0.10:
                    row[s] = 1

            # Secondary symptoms: 50% chance each
            for s in secondary:
                if np.random.random() > 0.50:
                    row[s] = 1

            # Noise: 0-1 random symptom from unrelated list
            all_disease_syms = set(primary + secondary)
            others = [s for s in SYMPTOMS if s not in all_disease_syms]
            n_noise = np.random.randint(0, 2)
            for s in np.random.choice(others, size=n_noise, replace=False):
                row[s] = 1

            row['prognosis'] = disease
            rows.append(row)

    df = pd.DataFrame(rows)
    return df


if __name__ == '__main__':
    os.makedirs('data', exist_ok=True)
    print("Generating training dataset...")
    df = generate_training_data()
    df.to_csv('data/Training.csv', index=False)
    print(f"Dataset created: {df.shape[0]} rows, {df.shape[1]} columns")
    print(f"Diseases: {df['prognosis'].nunique()}")
    print("Diseases in dataset:", list(df['prognosis'].unique()))
