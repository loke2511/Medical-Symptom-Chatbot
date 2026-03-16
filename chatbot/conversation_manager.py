"""
Conversation Manager - Doctor-style dialog for 15 diseases
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from chatbot.symptom_extractor import extract_symptoms, FOLLOWUP_QUESTIONS
from chatbot.predictor import DiseasePredictor
from data.dataset_generator import DISEASE_PRECAUTIONS, DISEASE_DESCRIPTIONS

# Disease-specific questions for all 15 diseases
DISEASE_SPECIFIC_QUESTIONS = {
    'Diabetes': [
        ("Do you feel very thirsty and drink water very frequently?", ['polyuria']),
        ("Do you urinate very often, especially at night?", ['polyuria']),
        ("Have you lost weight suddenly without trying to diet?", ['weight_loss']),
        ("Do you have blurred vision or difficulty seeing clearly?", ['blurred_and_distorted_vision']),
        ("Do you feel hungry all the time even after eating a full meal?", ['excessive_hunger', 'increased_appetite']),
        ("Do wounds or cuts on your body heal very slowly?", []),
        ("Do you feel restless, irritable or have irregular blood sugar?", ['restlessness', 'irregular_sugar_level']),
        ("Do your hands or feet tingle or feel numb?", []),
    ],
    'Heart Disease': [
        ("Do you have chest pain, pressure, or tightness?", ['chest_pain']),
        ("Do you feel short of breath even during light activity?", ['breathlessness']),
        ("Does pain spread to your left arm, jaw, or back?", []),
        ("Do you feel your heart pounding or beating irregularly?", ['palpitations', 'fast_heart_rate']),
        ("Do you sweat heavily without physical exertion?", ['sweating']),
        ("Do you feel very fatigued or weak even at rest?", ['fatigue']),
        ("Do you feel anxious or have a feeling of dread?", ['anxiety']),
    ],
    'Kidney Disease': [
        ("Do you feel a burning sensation when urinating?", ['burning_micturition']),
        ("Do you notice any blood or abnormal colour in your urine?", ['spotting_urination', 'dark_urine']),
        ("Do you have swelling in your legs, ankles, or face?", ['swelling_of_stomach', 'fluid_overload']),
        ("Do you feel nauseous or have a poor appetite?", ['nausea', 'loss_of_appetite']),
        ("Has your skin turned slightly yellow?", ['yellowish_skin']),
        ("Do you feel extremely tired or fatigued most of the day?", ['fatigue']),
        ("Do you urinate very little or very frequently?", ['polyuria']),
    ],
    'Liver Disease': [
        ("Has your skin or the whites of your eyes turned yellow?", ['yellowish_skin', 'yellowing_of_eyes']),
        ("Do you have pain in the upper right side of your abdomen?", ['abdominal_pain']),
        ("Is your urine dark or tea-coloured?", ['dark_urine']),
        ("Do you feel nauseous or have you vomited recently?", ['nausea', 'vomiting']),
        ("Have you lost your appetite or lost weight recently?", ['loss_of_appetite']),
        ("Do you feel exhausted and generally unwell?", ['fatigue', 'malaise']),
        ("Do you have itching all over your body?", ['itching']),
    ],
    'Stroke': [
        ("Did your symptoms come on suddenly — within seconds or minutes?", []),
        ("Do you have a sudden severe headache — the worst of your life?", ['headache']),
        ("Do you feel sudden weakness or numbness on one side of your body?", ['weakness_in_limbs']),
        ("Do you have difficulty speaking or understanding speech?", ['inability_to_speak', 'altered_sensorium']),
        ("Are you feeling confused or disoriented?", ['altered_sensorium']),
        ("Do you feel dizzy or have you suddenly lost your balance?", ['loss_of_balance', 'dizziness']),
        ("⚠️ These symptoms may be a STROKE — This is a medical EMERGENCY!", []),
    ],
    'Breast Cancer': [
        ("Have you noticed any lump or thickening in or around your breast?", []),
        ("Have you noticed changes in breast shape, size, or skin texture?", []),
        ("Do you have swollen lymph nodes in your armpit or neck?", ['swelled_lymph_nodes']),
        ("Have you had any unexplained weight loss recently?", ['weight_loss']),
        ("Do you feel generally fatigued or unwell for a long time?", ['fatigue']),
        ("Do you have a family history of breast cancer?", []),
    ],
    'Lung Cancer': [
        ("Do you have a persistent cough that has lasted more than 3 weeks?", ['cough']),
        ("Have you coughed up blood or blood-stained mucus?", ['blood_in_sputum']),
        ("Do you have chest pain that worsens when coughing or breathing deeply?", ['chest_pain']),
        ("Have you lost significant weight without trying?", ['weight_loss']),
        ("Do you feel short of breath during normal activities?", ['breathlessness']),
        ("Are you a smoker or have you been exposed to secondhand smoke?", []),
        ("Do you feel very tired most of the time?", ['fatigue']),
    ],
    'Malaria': [
        ("Do you have a high fever that comes and goes in cycles?", ['high_fever']),
        ("Do you get sudden chills or shivering attacks?", ['chills']),
        ("Do you sweat heavily after the fever breaks?", ['sweating']),
        ("Do you feel nauseous or have you vomited?", ['nausea', 'vomiting']),
        ("Do you have severe body aches or muscle pain?", ['muscle_pain']),
        ("Do you have a headache along with the fever?", ['headache']),
        ("Have you recently visited or do you live in a mosquito-prone area?", []),
        ("Do you have diarrhea along with the fever?", ['diarrhoea']),
    ],
    'Dengue': [
        ("Do you have sudden high fever above 102°F?", ['high_fever']),
        ("Do you have severe joint, bone, or muscle pain (breakbone fever)?", ['joint_pain', 'muscle_pain']),
        ("Do you have pain behind or around the eyes?", ['pain_behind_the_eyes']),
        ("Do you have a skin rash or red spots on your body?", ['skin_rash', 'red_spots_over_body']),
        ("Do you feel severely tired and weak?", ['fatigue']),
        ("Do you have nausea, vomiting, or loss of appetite?", ['nausea', 'vomiting', 'loss_of_appetite']),
        ("Do you have chills and back pain?", ['chills', 'back_pain']),
    ],
    'Typhoid': [
        ("Do you have a persistent high fever lasting several days?", ['high_fever']),
        ("Do you have abdominal pain or bloating?", ['abdominal_pain', 'belly_pain']),
        ("Do you have constipation or diarrhea?", ['constipation', 'diarrhoea']),
        ("Do you feel extremely weak or look very ill and toxic?", ['lethargy', 'malaise', 'toxic_look_(typhos)']),
        ("Do you have headache and chills with the fever?", ['headache', 'chills']),
        ("Have you eaten outside food or possibly contaminated water recently?", []),
        ("Do you feel nauseous or have you vomited?", ['nausea', 'vomiting']),
    ],
    'Hepatitis': [
        ("Has your skin or whites of your eyes turned yellow (jaundice)?", ['yellowish_skin', 'yellowing_of_eyes']),
        ("Is your urine very dark — brown or tea-coloured?", ['dark_urine']),
        ("Do you have pain in the upper right side of your abdomen?", ['abdominal_pain']),
        ("Do you feel extreme fatigue or weakness?", ['fatigue', 'lethargy']),
        ("Do you have nausea, vomiting, or a loss of appetite?", ['nausea', 'vomiting', 'loss_of_appetite']),
        ("Do you have joint pain or muscle aches?", ['joint_pain', 'muscle_pain']),
        ("Do you have a mild fever and generally feel unwell?", ['mild_fever', 'malaise']),
        ("Have you had contact with contaminated blood, food, or water?", []),
    ],
    'Pneumonia': [
        ("Do you have a persistent cough with phlegm or sputum?", ['cough', 'phlegm']),
        ("Do you have difficulty breathing or chest pain when breathing?", ['breathlessness', 'chest_pain']),
        ("Do you have high fever with chills and shaking?", ['high_fever', 'chills']),
        ("Do you sweat heavily?", ['sweating']),
        ("Do you feel very weak and unwell overall?", ['fatigue', 'malaise']),
        ("Is your heart beating faster than usual?", ['fast_heart_rate']),
        ("Is your sputum rusty-coloured or blood-tinged?", ['rusty_sputum']),
        ("Did symptoms start after a cold or flu that worsened?", []),
    ],
    'Hypertension': [
        ("Do you get frequent headaches, especially in the morning?", ['headache']),
        ("Do you feel dizzy or lightheaded sometimes?", ['dizziness']),
        ("Do you have difficulty concentrating or feel mentally foggy?", ['lack_of_concentration']),
        ("Do you feel pressure or tightness in your chest?", ['chest_pain']),
        ("Do you have a family history of high blood pressure or heart disease?", []),
        ("Have you had a blood pressure reading above 140/90 mmHg?", []),
        ("Do you consume excess salt or lead a sedentary lifestyle?", []),
    ],
    'Tuberculosis': [
        ("Do you have a cough that has lasted more than 2-3 weeks?", ['cough']),
        ("Have you coughed up blood or blood-stained mucus?", ['blood_in_sputum']),
        ("Do you sweat heavily at night without any physical reason?", ['sweating']),
        ("Have you lost significant weight without dieting?", ['weight_loss']),
        ("Do you have chest pain when breathing or coughing?", ['chest_pain']),
        ("Do you feel very tired and fatigued most of the time?", ['fatigue']),
        ("Do you have a persistent low-grade or high fever?", ['mild_fever', 'high_fever']),
        ("Do you have swollen lymph glands or loss of appetite?", ['swelled_lymph_nodes', 'loss_of_appetite']),
    ],
    "Parkinson's Disease": [
        ("Do you have tremors or shaking in your hands or legs when at rest?", ['muscle_weakness']),
        ("Is your movement slow or do you feel muscle stiffness?", ['movement_stiffness']),
        ("Do you have difficulty with balance or have you fallen recently?", ['loss_of_balance']),
        ("Has your handwriting become small or your voice much softer?", ['slurred_speech']),
        ("Do you feel depressed or anxious without a clear reason?", ['depression', 'anxiety']),
        ("Have you noticed a lack of facial expressions (masked face)?", []),
        ("Do you feel generally restless or have difficulty sleeping?", ['restlessness']),
    ],
}

# ── Category detection keywords ─────────────────────────────────────────────
SYMPTOM_CATEGORIES = {
    'digestive': [
        'stomach_pain', 'abdominal_pain', 'belly_pain', 'nausea', 'vomiting',
        'indigestion', 'diarrhoea', 'constipation', 'loss_of_appetite',
        'acidity', 'passage_of_gases', 'swelling_of_stomach'
    ],
    'respiratory': [
        'cough', 'breathlessness', 'phlegm', 'rusty_sputum', 'mucoid_sputum',
        'blood_in_sputum', 'congestion', 'throat_irritation', 'runny_nose', 'sinus_pressure'
    ],
    'fever_systemic': [
        'high_fever', 'mild_fever', 'chills', 'shivering', 'sweating', 'malaise'
    ],
    'liver_jaundice': [
        'yellowish_skin', 'yellowing_of_eyes', 'dark_urine', 'yellow_urine',
        'itching', 'acute_liver_failure'
    ],
    'urinary': [
        'burning_micturition', 'spotting_urination', 'foul_smell_of_urine',
        'continuous_feel_of_urine', 'bladder_discomfort', 'polyuria'
    ],
    'metabolic': [
        'polyuria', 'excessive_hunger', 'increased_appetite', 'irregular_sugar_level',
        'blurred_and_distorted_vision', 'weight_loss', 'weight_gain'
    ],
    'cardiac': [
        'chest_pain', 'palpitations', 'fast_heart_rate', 'breathlessness', 'anxiety'
    ],
    'neurological': [
        'weakness_in_limbs', 'inability_to_speak', 'altered_sensorium', 'loss_of_balance',
        'spinning_movements', 'movement_stiffness', 'slurred_speech', 'dizziness'
    ],
    'skin': [
        'itching', 'skin_rash', 'yellowish_skin', 'red_spots_over_body',
        'dischromic_patches', 'skin_peeling'
    ],
    'pain': [
        'joint_pain', 'muscle_pain', 'back_pain', 'neck_pain', 'headache',
        'knee_pain', 'hip_joint_pain', 'chest_pain', 'pain_behind_the_eyes'
    ],
}

# ── Category-specific smart follow-ups ───────────────────────────────────────
# Only RELEVANT questions are asked per symptom category
CATEGORY_FOLLOWUP = {
    'digestive': [
        ("Do you have any fever along with the stomach pain?", ['mild_fever', 'high_fever']),
        ("Do you have nausea or have you vomited?", ['nausea', 'vomiting']),
        ("Do you have diarrhea or loose stools?", ['diarrhoea']),
        ("Has your skin or eyes turned yellowish?", ['yellowish_skin', 'yellowing_of_eyes']),
        ("Is the pain on the upper right side, lower abdomen, or all over?", ['abdominal_pain']),
        ("Do you have constipation or difficulty passing stool?", ['constipation']),
        ("Have you eaten outside food or drunk contaminated water recently?", []),
        ("Do you feel extremely weak or generally unwell?", ['fatigue', 'malaise']),
        ("Is your urine dark or have an unusual colour?", ['dark_urine']),
    ],
    'respiratory': [
        ("How long have you had this cough — days, weeks, or months?", None),
        ("Do you cough up blood or blood-stained mucus?", ['blood_in_sputum']),
        ("Do you have high fever with chills?", ['high_fever', 'chills']),
        ("Do you have chest pain when breathing or coughing?", ['chest_pain']),
        ("Do you have thick phlegm or mucus when coughing?", ['phlegm', 'rusty_sputum']),
        ("Do you feel short of breath during normal activities?", ['breathlessness']),
        ("Do you have sweating at night?", ['sweating']),
        ("Have you lost significant weight without trying?", ['weight_loss']),
        ("Are you a smoker or have you been exposed to smoke?", []),
    ],
    'fever_systemic': [
        ("Is the fever very high (above 102°F) or mild?", ['high_fever', 'mild_fever']),
        ("Is the fever constant or does it come and go in cycles?", []),
        ("Do you get chills or shivering attacks with the fever?", ['chills', 'shivering']),
        ("Do you sweat heavily after the fever?", ['sweating']),
        ("Do you have body aches or muscle pain?", ['muscle_pain']),
        ("Do you have nausea or vomiting?", ['nausea', 'vomiting']),
        ("Do you have rash, red spots, or skin changes?", ['skin_rash', 'red_spots_over_body']),
        ("Do you have abdominal pain or diarrhea?", ['abdominal_pain', 'diarrhoea']),
        ("Have you recently been to a mosquito-prone area?", []),
    ],
    'liver_jaundice': [
        ("Is your urine dark or tea-coloured?", ['dark_urine', 'yellow_urine']),
        ("Do you have pain in the upper right side of your abdomen?", ['abdominal_pain']),
        ("Do you have nausea, vomiting, or loss of appetite?", ['nausea', 'vomiting', 'loss_of_appetite']),
        ("Do you have itching all over the body?", ['itching']),
        ("Do you drink alcohol regularly or heavily?", ['history_of_alcohol_consumption']),
        ("Do you feel very fatigued and generally unwell?", ['fatigue', 'malaise']),
        ("Do you have joint pain or muscle aches?", ['joint_pain', 'muscle_pain']),
    ],
    'urinary': [
        ("Does it burn or sting when you urinate?", ['burning_micturition']),
        ("Do you feel the urge to urinate constantly but little comes out?", ['continuous_feel_of_urine']),
        ("Is your urine cloudy, dark, or does it smell bad?", ['foul_smell_of_urine', 'dark_urine']),
        ("Do you have swelling in your legs, ankles, or face?", ['fluid_overload', 'swelling_of_stomach']),
        ("Do you have fever along with the urinary symptoms?", ['mild_fever', 'high_fever']),
        ("Do you have pain in your lower back or abdomen?", ['back_pain', 'abdominal_pain']),
    ],
    'metabolic': [
        ("Do you feel very thirsty and drink a lot of water?", ['polyuria']),
        ("Do you urinate very frequently, especially at night?", ['polyuria']),
        ("Do you have blurred vision or difficulty seeing clearly?", ['blurred_and_distorted_vision']),
        ("Do you feel extremely hungry even after eating?", ['excessive_hunger']),
        ("Do you feel very tired or lethargic most of the time?", ['fatigue', 'lethargy']),
        ("Do your hands or feet tingle or feel numb?", []),
        ("Do wounds or cuts heal very slowly on your body?", []),
    ],
    'cardiac': [
        ("Is the chest pain crushing, squeezing, or pressure-like?", ['chest_pain']),
        ("Does the pain spread to your left arm, jaw, or back?", []),
        ("Do you feel your heart racing or beating irregularly?", ['palpitations', 'fast_heart_rate']),
        ("Do you feel short of breath even at rest?", ['breathlessness']),
        ("Do you sweat heavily without physical activity?", ['sweating']),
        ("Do you feel very anxious or have a sense of doom?", ['anxiety']),
        ("⚠️ If your chest pain is severe, this may be a HEART ATTACK — call an ambulance!", []),
    ],
    'neurological': [
        ("Did these symptoms come on suddenly — within seconds or minutes?", []),
        ("Do you feel weakness or numbness on ONE side of your body?", ['weakness_in_limbs']),
        ("Do you have difficulty speaking, finding words?", ['inability_to_speak', 'altered_sensorium']),
        ("Do you feel confused or disoriented?", ['altered_sensorium']),
        ("Do you feel unsteady or lose your balance?", ['loss_of_balance']),
        ("Do your hands or limbs shake when at rest?", ['movement_stiffness']),
        ("Is it a headache — if yes, is it severe or mild?", ['headache']),
        ("⚠️ Sudden one-sided weakness + speech difficulty = possible STROKE — EMERGENCY!", []),
    ],
    'skin': [
        ("Is the skin condition itchy?", ['itching']),
        ("Has your skin or eyes turned yellow?", ['yellowish_skin', 'yellowing_of_eyes']),
        ("Do you have a rash with blisters or pus?", ['skin_rash', 'blister']),
        ("Are there red spots appearing all over your body?", ['red_spots_over_body']),
        ("Do you have a fever along with the skin symptoms?", ['high_fever', 'mild_fever']),
        ("Have you been in contact with anyone with similar symptoms?", []),
    ],
    'pain': [
        ("Where exactly is the pain? (knee, back, neck, chest, abdomen?)", ['joint_pain']),
        ("Is the pain worse in the morning or constant throughout the day?", ['movement_stiffness']),
        ("Do your joints swell or feel warm to touch?", ['swelling_joints']),
        ("Do you have difficulty walking or moving?", ['painful_walking']),
        ("Is the headache one-sided and throbbing?", ['headache']),
        ("Do you have any fever along with the pain?", ['mild_fever', 'high_fever']),
    ],
    'general': [
        ("How long have you had these symptoms — hours, days, weeks, or months?", None),
        ("Do you have any fever?", ['mild_fever', 'high_fever']),
        ("Do you feel nauseous or have you vomited?", ['nausea', 'vomiting']),
        ("Do you feel very tired or weak?", ['fatigue']),
        ("Have you lost or gained weight recently?", ['weight_loss', 'weight_gain']),
        ("Do you have any cough?", ['cough']),
    ]
}

MIN_CONFIDENCE = 35.0
MIN_SYMPTOMS   = 5
MAX_FOLLOWUPS  = 12
ROUTING_MIN    = 5


class ConversationManager:
    def __init__(self, symptoms_list):
        self.symptoms_list = symptoms_list
        self.predictor = DiseasePredictor()
        self.sessions = {}

    def new_session(self, session_id):
        self.sessions[session_id] = {
            'detected_symptoms': [],
            'asked_questions': [],
            'pending_symptoms': [],
            'followup_count': 0,
            'state': 'greeting',
            'probable_disease': None,
            'category': None,
            'history': []
        }

    def get_session(self, session_id):
        if session_id not in self.sessions:
            self.new_session(session_id)
        return self.sessions[session_id]

    def reset_session(self, session_id):
        self.new_session(session_id)

    # Greetings / small talk words
    GREETINGS = ['hi', 'hey', 'hello', 'hii', 'helo', 'good morning', 'good evening',
                 'good afternoon', 'howdy', 'sup', 'what\'s up', 'namaste', 'hi there',
                 'hey there', 'greetings', 'yo']
    THANKS    = ['thank', 'thanks', 'thank you', 'thx', 'ty', 'great', 'ok', 'okay', 'bye', 'goodbye']

    def process_message(self, session_id, user_message):
        session = self.get_session(session_id)
        session['history'].append({'role': 'user', 'content': user_message})
        text = user_message.lower().strip()

        # Reset command
        if any(w in text for w in ['restart', 'reset', 'start over', 'begin again']):
            self.reset_session(session_id)
            r = self._greeting()
            self.sessions[session_id]['history'].append({'role': 'bot', 'content': r['message']})
            return r

        # Handle small talk / greetings
        if any(text == g or text.startswith(g + ' ') for g in self.GREETINGS):
            r = {
                'message': (
                    "👋 Hello! Nice to meet you!\n\n"
                    "I'm **MedBot** — your AI medical assistant. I can help identify possible diseases "
                    "based on your symptoms.\n\n"
                    "Please describe what symptoms you're experiencing right now, and I'll guide you through a few questions.\n\n"
                    "*Example: \"I have fever and headache\" or \"I feel very tired and have a cough\"*"
                ),
                'type': 'followup',
                'symptoms': []
            }
            session['history'].append({'role': 'bot', 'content': r['message']})
            session['state'] = 'greeting'  # Stay in greeting until symptoms given
            return r

        # Handle thanks / goodbye
        if any(w in text for w in self.THANKS) and session['state'] != 'collecting':
            r = {
                'message': (
                    "You're welcome! 😊\n\n"
                    "Remember to **consult a qualified doctor** for proper medical advice.\n\n"
                    "Type your symptoms anytime if you need help again!"
                ),
                'type': 'followup',
                'symptoms': session.get('detected_symptoms', [])
            }
            session['history'].append({'role': 'bot', 'content': r['message']})
            return r

        state = session['state']
        if state == 'greeting':
            return self._handle_initial(session_id, session, user_message)
        elif state == 'collecting':
            return self._handle_collecting(session_id, session, user_message)
        elif state == 'done':
            return self._handle_done(session_id, session, user_message)

    # ── Greeting ──────────────────────────────────────────────────
    def _greeting(self):
        return {
            'message': (
                "👋 Hello! I'm **MedBot**, your AI medical assistant.\n\n"
                "Please describe your symptoms and I'll ask several targeted follow-up questions "
                "— just like a doctor — before giving you a prediction.\n\n"
                "*Example: \"I have fever and headache\" or \"I'm feeling very tired\"*\n\n"
                "⚠️ **Disclaimer:** This is a pre-screening tool only, not a medical diagnosis."
            ),
            'type': 'greeting',
            'symptoms': []
        }

    # ── Initial message ───────────────────────────────────────────
    def _handle_initial(self, session_id, session, user_message):
        new_symptoms = extract_symptoms(user_message, self.symptoms_list)
        session['detected_symptoms'] = list(set(session['detected_symptoms'] + new_symptoms))
        session['state'] = 'collecting'

        if not new_symptoms:
            r = {
                'message': (
                    "I couldn't identify specific symptoms from that description.\n\n"
                    "Could you describe how you're feeling in more detail?\n\n"
                    "*For example: \"I have fever, headache, and body pain for 3 days\"*"
                ),
                'type': 'clarification',
                'symptoms': []
            }
            session['history'].append({'role': 'bot', 'content': r['message']})
            return r

        noted = self._fmt(new_symptoms)
        question = self._next_question(session)

        if question:
            msg = f"I've noted: **{noted}**\n\n🩺 Let me ask you a few follow-up questions to understand better.\n\n{question}"
        else:
            return self._make_prediction(session_id, session)

        r = {'message': msg, 'type': 'followup', 'symptoms': session['detected_symptoms']}
        session['history'].append({'role': 'bot', 'content': r['message']})
        return r

    # ── Collecting answers ────────────────────────────────────────
    def _handle_collecting(self, session_id, session, user_message):
        text = user_message.lower().strip()

        YES = ['yes', 'yeah', 'yep', 'y', 'correct', 'right', 'sure', 'absolutely', 'definitely', 'of course']
        NO  = ['no', 'nope', 'n', 'not really', 'negative', 'nah', 'never']
        SOMETIMES = ['sometimes', 'occasionally', 'a little', 'mild', 'slight', 'a bit']

        if text in YES:
            for s in session.get('pending_symptoms', []):
                if s and s not in session['detected_symptoms'] and s in self.symptoms_list:
                    session['detected_symptoms'].append(s)
        elif text in NO:
            pass  # Denied — skip
        elif text in SOMETIMES:
            pending = session.get('pending_symptoms', [])
            if pending and pending[0] in self.symptoms_list:
                if pending[0] not in session['detected_symptoms']:
                    session['detected_symptoms'].append(pending[0])
        else:
            # Free text — extract more symptoms
            new_syms = extract_symptoms(user_message, self.symptoms_list)
            session['detected_symptoms'] = list(set(session['detected_symptoms'] + new_syms))

        session['followup_count'] += 1
        syms = session['detected_symptoms']

        # Decide whether to predict now
        enough_syms = len(syms) >= MIN_SYMPTOMS
        enough_qs   = session['followup_count'] >= MAX_FOLLOWUPS

        if enough_syms:
            preds = self.predictor.predict(syms, top_n=1)
            if preds and preds[0]['confidence'] >= MIN_CONFIDENCE:
                return self._make_prediction(session_id, session)

        if enough_qs:
            return self._make_prediction(session_id, session)

        question = self._next_question(session)
        if not question:
            return self._make_prediction(session_id, session)

        r = {'message': question, 'type': 'followup', 'symptoms': syms}
        session['history'].append({'role': 'bot', 'content': r['message']})
        return r

    # ── Detect symptom category ─────────────────────────────────
    def _detect_category(self, syms):
        scores = {cat: sum(1 for s in syms if s in cat_syms)
                  for cat, cat_syms in SYMPTOM_CATEGORIES.items()}
        best = max(scores, key=scores.get)
        return best if scores[best] > 0 else 'general'

    # ── Pick next question ────────────────────────────────────────
    def _next_question(self, session):
        syms = session['detected_symptoms']

        # Detect and cache symptom category
        if not session.get('category'):
            session['category'] = self._detect_category(syms)
        category = session['category']

        # Step 1: Ask ONLY category-relevant questions first
        cat_questions = CATEGORY_FOLLOWUP.get(category, CATEGORY_FOLLOWUP['general'])
        for q, related in cat_questions:
            if q not in session['asked_questions']:
                # Skip question if symptom already detected
                if related and any(s in syms for s in related if s):
                    session['asked_questions'].append(q)
                    continue
                session['asked_questions'].append(q)
                session['pending_symptoms'] = related or []
                return f"🩺 {q}"

        # Step 2: After category questions, route to disease-specific if confident
        probable = None
        if len(syms) >= ROUTING_MIN:
            preds = self.predictor.predict(syms, top_n=1)
            if preds and preds[0]['confidence'] >= 40:
                probable = preds[0]['disease']
                session['probable_disease'] = probable

        if probable and probable in DISEASE_SPECIFIC_QUESTIONS:
            for q, related in DISEASE_SPECIFIC_QUESTIONS[probable]:
                if q not in session['asked_questions']:
                    session['asked_questions'].append(q)
                    session['pending_symptoms'] = related or []
                    return f"🩺 {q}"

        return None

    # ── After done ────────────────────────────────────────────────
    def _handle_done(self, session_id, session, user_message):
        text = user_message.lower()
        if any(w in text for w in ['yes', 'another', 'more', 'again', 'new', 'sure']):
            self.reset_session(session_id)
            r = self._greeting()
            self.sessions[session_id]['history'].append({'role': 'bot', 'content': r['message']})
            return r
        r = {
            'message': (
                "Thank you for using MedBot! 🏥\n\n"
                "Please remember to **consult a qualified doctor** for proper diagnosis and treatment.\n\n"
                "Type **\"restart\"** anytime to check new symptoms."
            ),
            'type': 'farewell',
            'symptoms': session['detected_symptoms']
        }
        session['history'].append({'role': 'bot', 'content': r['message']})
        return r

    # ── Make prediction ───────────────────────────────────────────
    def _make_prediction(self, session_id, session):
        session['state'] = 'done'
        syms = session['detected_symptoms']

        if not syms:
            r = {
                'message': (
                    "I wasn't able to collect enough symptom information.\n\n"
                    "Please describe your symptoms more clearly, or type **\"restart\"** to begin again."
                ),
                'type': 'error',
                'symptoms': []
            }
            session['history'].append({'role': 'bot', 'content': r['message']})
            return r

        predictions = self.predictor.predict(syms, top_n=3)

        if not predictions:
            r = {
                'message': (
                    "I couldn't make a confident prediction with the information provided.\n\n"
                    "Please **consult a doctor** for proper evaluation.\n\n"
                    "Type **\"restart\"** to try again."
                ),
                'type': 'error',
                'symptoms': syms
            }
            session['history'].append({'role': 'bot', 'content': r['message']})
            return r

        top = predictions[0]
        disease = top['disease']
        precautions = DISEASE_PRECAUTIONS.get(disease, ['Consult a doctor immediately'])
        description = DISEASE_DESCRIPTIONS.get(disease, 'A medical condition requiring professional evaluation.')

        r = {
            'message': f"Based on **{len(syms)} symptoms** collected, here is my assessment.",
            'type': 'prediction',
            'symptoms': syms,
            'predictions': predictions,
            'top_disease': disease,
            'confidence': top['confidence'],
            'description': description,
            'precautions': precautions,
        }
        session['history'].append({'role': 'bot', 'content': r['message']})
        return r

    def _fmt(self, symptoms):
        return ', '.join([s.replace('_', ' ').title() for s in symptoms[:5]])
