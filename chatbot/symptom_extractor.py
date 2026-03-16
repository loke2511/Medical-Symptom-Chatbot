"""
Symptom Extractor - Maps natural language to symptom names
"""
import re
from fuzzywuzzy import fuzz

# Symptom synonyms/keywords mapping
SYMPTOM_SYNONYMS = {
    'itching': ['itch', 'itchy', 'itching', 'scratching', 'scratch'],
    'skin_rash': ['rash', 'skin rash', 'rashes', 'skin eruption', 'hives', 'spots on skin'],
    'nodal_skin_eruptions': ['skin bumps', 'nodules', 'eruptions', 'skin lumps'],
    'continuous_sneezing': ['sneezing', 'sneeze', 'cant stop sneezing', 'repetitive sneezing'],
    'shivering': ['shiver', 'shivering', 'trembling', 'tremors', 'shaking'],
    'chills': ['chills', 'feeling cold', 'cold sensation', 'chilly', 'cold sweats'],
    'joint_pain': ['joint pain', 'joint ache', 'joints hurt', 'joints aching', 'joint inflammation'],
    'stomach_pain': ['stomach pain', 'stomach ache', 'stomach cramps', 'tummy pain', 'belly ache'],
    'acidity': ['acidity', 'acid reflux', 'heartburn', 'burning stomach', 'sour stomach'],
    'ulcers_on_tongue': ['tongue ulcers', 'mouth ulcers', 'sores on tongue', 'canker sores'],
    'muscle_wasting': ['muscle wasting', 'muscle loss', 'muscle shrinking', 'thin muscles'],
    'vomiting': ['vomiting', 'vomit', 'throwing up', 'puke', 'puking', 'threw up'],
    'burning_micturition': ['burning urination', 'burning while urinating', 'pain when urinating', 'painful urination'],
    'spotting_urination': ['spotting urine', 'blood in urine', 'dark urine spots'],
    'fatigue': ['fatigue', 'tired', 'exhausted', 'tiredness', 'weakness', 'no energy', 'lethargic', 'worn out'],
    'weight_gain': ['weight gain', 'gaining weight', 'getting fat', 'obesity', 'overweight'],
    'anxiety': ['anxiety', 'anxious', 'nervous', 'worried', 'panic', 'stress', 'scared'],
    'cold_hands_and_feets': ['cold hands', 'cold feet', 'cold extremities', 'hands and feet cold'],
    'mood_swings': ['mood swings', 'mood changes', 'emotional', 'irritable mood'],
    'weight_loss': ['weight loss', 'losing weight', 'sudden weight loss', 'lost weight', 'thin'],
    'restlessness': ['restlessness', 'restless', 'cant sit still', 'agitated'],
    'lethargy': ['lethargy', 'lethargic', 'sluggish', 'slow', 'no motivation'],
    'patches_in_throat': ['throat patches', 'white patches throat', 'sore throat patches'],
    'irregular_sugar_level': ['irregular sugar', 'blood sugar fluctuation', 'sugar level changes'],
    'cough': ['cough', 'coughing', 'dry cough', 'wet cough', 'persistent cough', 'hacking'],
    'high_fever': ['high fever', 'high temperature', 'very high fever', '104 fever', '103 fever'],
    'sunken_eyes': ['sunken eyes', 'hollow eyes', 'dark circles', 'deep set eyes'],
    'breathlessness': ['breathlessness', 'shortness of breath', 'difficulty breathing', 'cant breathe', 'hard to breathe', 'breathing difficulty'],
    'sweating': ['sweating', 'sweat', 'excessive sweat', 'night sweats', 'perspiration'],
    'dehydration': ['dehydration', 'dehydrated', 'not drinking enough', 'dry mouth'],
    'indigestion': ['indigestion', 'upset stomach', 'poor digestion', 'bloating after eating'],
    'headache': ['headache', 'head pain', 'head ache', 'head hurts', 'migraine', 'throbbing head'],
    'yellowish_skin': ['yellow skin', 'yellowish skin', 'jaundice skin', 'skin turned yellow'],
    'dark_urine': ['dark urine', 'brown urine', 'cola colored urine', 'dark colored pee'],
    'nausea': ['nausea', 'nauseous', 'feel like vomiting', 'want to vomit', 'sick to stomach', 'queasy'],
    'loss_of_appetite': ['loss of appetite', 'no appetite', 'not hungry', 'dont want to eat', 'poor appetite'],
    'pain_behind_the_eyes': ['eye pain', 'pain behind eyes', 'eye ache', 'pain in eyes'],
    'back_pain': ['back pain', 'back ache', 'lower back pain', 'upper back pain', 'spine pain'],
    'constipation': ['constipation', 'cant poop', 'no bowel movement', 'hard stool', 'not passing stool'],
    'abdominal_pain': ['abdominal pain', 'belly pain', 'stomach cramps', 'abdominal cramps', 'gut pain'],
    'diarrhoea': ['diarrhea', 'diarrhoea', 'loose motion', 'loose stools', 'watery stool', 'frequent stool'],
    'mild_fever': ['mild fever', 'slight fever', 'low fever', 'low grade fever', '99 fever', '100 fever'],
    'yellow_urine': ['yellow urine', 'dark yellow urine', 'very yellow pee'],
    'yellowing_of_eyes': ['yellow eyes', 'jaundice eyes', 'whites of eyes yellow', 'eyes turning yellow'],
    'acute_liver_failure': ['liver failure', 'liver problem', 'liver disease'],
    'fluid_overload': ['fluid retention', 'water retention', 'body swelling', 'edema'],
    'swelling_of_stomach': ['swollen stomach', 'bloated stomach', 'distended abdomen', 'swollen belly'],
    'swelled_lymph_nodes': ['swollen lymph nodes', 'swollen glands', 'lumps in neck', 'neck swelling'],
    'malaise': ['malaise', 'general weakness', 'unwell', 'feeling sick', 'not feeling well'],
    'blurred_and_distorted_vision': ['blurred vision', 'blurry vision', 'vision problems', 'cant see clearly', 'double vision'],
    'phlegm': ['phlegm', 'mucus', 'sputum', 'thick mucus', 'coughing up mucus'],
    'throat_irritation': ['sore throat', 'throat irritation', 'throat pain', 'scratchy throat', 'throat discomfort'],
    'redness_of_eyes': ['red eyes', 'eye redness', 'bloodshot eyes', 'pink eye'],
    'sinus_pressure': ['sinus pressure', 'sinus pain', 'sinus congestion', 'sinus headache'],
    'runny_nose': ['runny nose', 'running nose', 'nose dripping', 'nasal discharge'],
    'congestion': ['nasal congestion', 'stuffy nose', 'blocked nose', 'nose blocked'],
    'chest_pain': ['chest pain', 'chest tightness', 'chest pressure', 'tight chest', 'chest discomfort'],
    'weakness_in_limbs': ['weak arms', 'weak legs', 'limb weakness', 'arms and legs weak'],
    'fast_heart_rate': ['fast heartbeat', 'rapid heart rate', 'palpitations', 'heart racing', 'heart pounding'],
    'pain_during_bowel_motions': ['pain during defecation', 'painful bowel', 'pain pooping'],
    'pain_in_anal_region': ['anal pain', 'rectal pain', 'pain in butt', 'anus pain'],
    'bloody_stool': ['blood in stool', 'bloody stool', 'blood in poop', 'rectal bleeding'],
    'irritation_in_anus': ['anal irritation', 'itchy anus', 'rectal itching'],
    'neck_stiffness': ['neck stiffness', 'stiff neck', 'cant move neck', 'neck rigid'],
    'altered_sensorium': ['confusion', 'disoriented', 'not aware', 'mental confusion', 'altered consciousness'],
    'red_spots_over_body': ['red spots', 'spots all over', 'body rash', 'red dots on body'],
    'abnormal_menstruation': ['irregular periods', 'missed period', 'abnormal periods', 'menstrual problems'],
    'dischromic_patches': ['skin patches', 'discolored patches', 'white patches skin'],
    'watering_from_eyes': ['watery eyes', 'eyes watering', 'tearing', 'tears constantly'],
    'increased_appetite': ['increased hunger', 'always hungry', 'excessive hunger', 'eating too much'],
    'polyuria': ['frequent urination', 'urinating too much', 'peeing a lot', 'excessive urination'],
    'family_history': ['family history', 'runs in family', 'hereditary', 'genetic condition', 'family has'],
    'mucoid_sputum': ['mucus cough', 'mucoid sputum', 'thick phlegm', 'sticky mucus'],
    'rusty_sputum': ['rusty sputum', 'rust colored sputum', 'reddish phlegm'],
    'lack_of_concentration': ['cant concentrate', 'difficulty focusing', 'brain fog', 'memory problems'],
    'visual_disturbances': ['vision disturbance', 'visual problems', 'flashes in vision', 'visual aura'],
    'blood_in_sputum': ['blood in sputum', 'coughing blood', 'blood in mucus', 'bloody cough', 'hemoptysis'],
    'prominent_veins_on_calf': ['varicose veins', 'bulging veins', 'visible veins legs'],
    'palpitations': ['heart palpitations', 'heart fluttering', 'irregular heartbeat', 'heart skipping'],
    'painful_walking': ['pain walking', 'cant walk properly', 'limping', 'difficulty walking'],
    'pus_filled_pimples': ['pus pimples', 'pimples with pus', 'pustules', 'infected pimples'],
    'blackheads': ['blackheads', 'clogged pores', 'black spots on face'],
    'skin_peeling': ['skin peeling', 'peeling skin', 'skin flaking', 'shedding skin'],
    'silver_like_dusting': ['silver scales', 'scaly skin', 'silvery patches'],
    'small_dents_in_nails': ['nail pitting', 'dents in nails', 'nail problems'],
    'inflammatory_nails': ['nail inflammation', 'painful nails', 'swollen nails'],
    'blister': ['blisters', 'fluid filled bumps', 'water blisters'],
    'red_sore_around_nose': ['red sores nose', 'crusty nose', 'sores around nose'],
    'yellow_crust_ooze': ['yellow crust', 'oozing skin', 'weeping sores'],
    'neck_pain': ['neck pain', 'neck ache', 'stiff neck pain'],
    'dizziness': ['dizziness', 'dizzy', 'lightheaded', 'feel faint', 'giddy', 'spinning feeling'],
    'loss_of_balance': ['loss of balance', 'cant balance', 'falling', 'unsteady', 'balance issues'],
    'depression': ['depression', 'depressed', 'sad', 'hopeless', 'no motivation', 'feeling low'],
    'irritability': ['irritability', 'irritable', 'short tempered', 'easily angered', 'grumpy'],
    'muscle_pain': ['muscle pain', 'muscle ache', 'body ache', 'muscles hurt', 'myalgia'],
    'knee_pain': ['knee pain', 'knee ache', 'knee hurts', 'joint pain knee'],
    'hip_joint_pain': ['hip pain', 'hip joint pain', 'hip ache'],
    'swelling_joints': ['swollen joints', 'joint swelling', 'inflamed joints'],
    'movement_stiffness': ['stiff joints', 'movement stiffness', 'joints hard to move', 'morning stiffness'],
    'spinning_movements': ['vertigo', 'room spinning', 'spinning sensation', 'dizzy spinning'],
    'unsteadiness': ['unsteady', 'wobbly', 'balance problems'],
    'bladder_discomfort': ['bladder discomfort', 'bladder pain', 'uncomfortable bladder'],
    'foul_smell_of_urine': ['smelly urine', 'foul urine', 'urine odor', 'bad smelling pee'],
    'continuous_feel_of_urine': ['always feel like urinating', 'urgency to urinate', 'urine urgency'],
    'cramps': ['cramps', 'muscle cramps', 'leg cramps', 'muscle spasms'],
    'bruising': ['bruising', 'easy bruising', 'bruises', 'black and blue'],
    'obesity': ['obesity', 'obese', 'very overweight', 'morbidly obese'],
    'swollen_legs': ['swollen legs', 'leg swelling', 'puffy legs', 'edema legs'],
    'puffy_face_and_eyes': ['puffy face', 'swollen face', 'puffy eyes', 'facial swelling'],
    'enlarged_thyroid': ['enlarged thyroid', 'goiter', 'neck lump', 'thyroid swelling'],
    'brittle_nails': ['brittle nails', 'weak nails', 'nails breaking', 'fragile nails'],
    'excessive_hunger': ['excessive hunger', 'always hungry', 'constant hunger', 'increased appetite'],
    'slurred_speech': ['slurred speech', 'difficulty speaking', 'speech problems', 'cant speak clearly'],
    'muscle_weakness': ['muscle weakness', 'weak muscles', 'cant lift', 'arms feel weak'],
    'stiff_neck': ['stiff neck', 'neck stiffness', 'neck rigid', 'cant turn neck'],
    'history_of_alcohol_consumption': ['alcohol history', 'heavy drinker', 'alcoholic', 'drinks a lot'],
    'distention_of_abdomen': ['bloated abdomen', 'distended belly', 'pot belly', 'abdominal distension'],
    'loss_of_smell': ['loss of smell', 'cant smell', 'no sense of smell', 'anosmia'],
    'high_fever': ['high fever', 'very high temperature', 'fever above 102', '103 104 fever'],
    'mild_fever': ['mild fever', 'slight fever', 'low grade fever', '99 100 101 fever'],
    'fever': ['fever', 'temperature', 'running temperature', 'body hot', 'have fever'],
    'passage_of_gases': ['gas', 'flatulence', 'passing gas', 'bloating', 'gassy'],
    'internal_itching': ['internal itching', 'itching inside', 'itching sensation inside'],
    'toxic_look_(typhos)': ['toxic appearance', 'very ill looking', 'typhoid look'],
    'swollen_blood_vessels': ['swollen veins', 'varicose veins', 'prominent blood vessels'],
    'swollen_extremeties': ['swollen limbs', 'swollen hands feet', 'extremity swelling'],
}

# Follow-up question templates by symptom category
FOLLOWUP_QUESTIONS = {
    'fever': [
        ("Do you have chills or shivering along with the fever?", ["chills", "shivering"]),
        ("Are you sweating excessively?", ["sweating"]),
        ("How high is the fever? Is it high (above 102°F / 39°C)?", ["high_fever"]),
    ],
    'headache': [
        ("Is your headache throbbing or pulsating?", ["migraine"]),
        ("Do you feel nauseous along with the headache?", ["nausea"]),
        ("Do you have sensitivity to light or blurred vision?", ["blurred_and_distorted_vision", "visual_disturbances"]),
    ],
    'cough': [
        ("Is your cough dry or do you cough up mucus/phlegm?", ["phlegm", "mucoid_sputum"]),
        ("Do you have chest pain along with the cough?", ["chest_pain"]),
        ("Do you have difficulty breathing or shortness of breath?", ["breathlessness"]),
        ("Have you coughed up any blood?", ["blood_in_sputum"]),
    ],
    'nausea': [
        ("Have you actually vomited?", ["vomiting"]),
        ("Do you have stomach pain or abdominal cramps?", ["stomach_pain", "abdominal_pain"]),
        ("Have you noticed any yellowing of your skin or eyes?", ["yellowish_skin", "yellowing_of_eyes"]),
    ],
    'fatigue': [
        ("Have you lost weight recently without trying?", ["weight_loss"]),
        ("Do you feel breathless even during light activity?", ["breathlessness"]),
        ("Do you feel restless or have difficulty sleeping?", ["restlessness"]),
    ],
    'pain': [
        ("Where exactly is the pain? Is it in your joints, muscles, or chest?", None),
        ("Is the pain constant or does it come and go?", None),
        ("Does anything make the pain better or worse?", None),
    ],
    'skin': [
        ("Is there itching along with the skin changes?", ["itching"]),
        ("Do you have a rash or spots on the skin?", ["skin_rash", "red_spots_over_body"]),
        ("Are you experiencing any skin peeling or flaking?", ["skin_peeling"]),
    ],
    'urination': [
        ("Is there a burning sensation when you urinate?", ["burning_micturition"]),
        ("Is the urine dark colored?", ["dark_urine"]),
        ("Do you feel the urge to urinate very frequently?", ["polyuria", "continuous_feel_of_urine"]),
    ],
    'general': [
        ("Do you have any family history of this kind of illness?", ["family_history"]),
        ("How long have you been experiencing these symptoms?", None),
        ("Do you have any loss of appetite?", ["loss_of_appetite"]),
    ]
}

def normalize_text(text):
    """Normalize input text"""
    text = text.lower().strip()
    text = re.sub(r'[^\w\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text

def extract_symptoms(user_text, all_symptoms):
    """Extract symptoms from natural language using keyword matching + fuzzy matching"""
    text = normalize_text(user_text)
    detected = []
    
    # Handle fever variants first
    if any(w in text for w in ['fever', 'temperature', 'body hot', 'running temperature']):
        if any(w in text for w in ['high', '102', '103', '104', '39', '40']):
            if 'high_fever' not in detected:
                detected.append('high_fever')
        else:
            if 'mild_fever' not in detected:
                detected.append('mild_fever')
    
    # Check all synonym mappings
    for symptom, keywords in SYMPTOM_SYNONYMS.items():
        if symptom not in all_symptoms:
            continue
        for keyword in keywords:
            if keyword in text:
                if symptom not in detected:
                    detected.append(symptom)
                break
    
    # Fuzzy matching for unmatched terms
    words = text.split()
    for i in range(len(words)):
        for j in range(i+1, min(i+4, len(words)+1)):
            phrase = ' '.join(words[i:j])
            if len(phrase) < 4:
                continue
            for symptom, keywords in SYMPTOM_SYNONYMS.items():
                if symptom in detected:
                    continue
                if symptom not in all_symptoms:
                    continue
                for keyword in keywords:
                    if len(keyword) < 4:
                        continue
                    ratio = fuzz.partial_ratio(phrase, keyword)
                    if ratio >= 85:
                        if symptom not in detected:
                            detected.append(symptom)
                        break
    
    return detected

def get_follow_up_category(symptoms):
    """Determine best follow-up category based on detected symptoms"""
    if any(s in symptoms for s in ['high_fever', 'mild_fever', 'chills', 'sweating']):
        return 'fever'
    if 'headache' in symptoms:
        return 'headache'
    if 'cough' in symptoms:
        return 'cough'
    if 'nausea' in symptoms or 'vomiting' in symptoms:
        return 'nausea'
    if 'fatigue' in symptoms:
        return 'fatigue'
    if any(s in symptoms for s in ['skin_rash', 'itching', 'red_spots_over_body']):
        return 'skin'
    if any(s in symptoms for s in ['burning_micturition', 'polyuria', 'dark_urine']):
        return 'urination'
    return 'general'
