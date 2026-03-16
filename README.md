# 🏥 MedBot — AI Medical Symptom Chatbot

> A doctor-style conversational AI that predicts possible diseases from natural language symptom descriptions.

![Python](https://img.shields.io/badge/Python-3.8+-blue?style=for-the-badge&logo=python)
![Flask](https://img.shields.io/badge/Flask-2.x-black?style=for-the-badge&logo=flask)
![ML](https://img.shields.io/badge/ML-Random%20Forest-green?style=for-the-badge)
![Diseases](https://img.shields.io/badge/Diseases-15-red?style=for-the-badge)

---

## 🎯 Overview

MedBot is an AI-powered medical symptom chatbot that uses a conversational approach to collect symptoms and predict possible diseases — just like a real doctor's consultation.

Instead of filling out a boring form, the user simply types their symptoms in natural language, and MedBot asks intelligent, **category-aware follow-up questions** to narrow down the diagnosis.

---

## 🩺 How It Works

```
User: "I have stomach pain"
Bot: "Do you have any fever along with the stomach pain?"
Bot: "Do you have nausea or have you vomited?"
Bot: "Has your skin or eyes turned yellowish?"
Bot: "Have you eaten outside food recently?"
       ↓
🔬 Prediction: Typhoid (72% confidence)
💊 Precautions: Take antibiotics, drink boiled water...
```

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🗣️ Natural Language Input | Type symptoms just like you'd tell a doctor |
| 🧠 Smart Category Detection | Detects symptom type (digestive, respiratory, cardiac...) |
| ❓ Targeted Follow-up Questions | Only asks relevant questions for your symptoms |
| 🔬 ML Disease Prediction | Random Forest classifier with 15 diseases |
| 📊 Confidence Score | Shows prediction confidence percentage |
| 💊 Precautions | Disease-specific recommended actions |
| 🔄 Session Memory | Remembers all symptoms during conversation |
| 🎨 Premium Dark UI | Glassmorphism design with smooth animations |

---

## 🏥 Diseases Covered (15)

1. Diabetes
2. Heart Disease
3. Kidney Disease
4. Liver Disease
5. Stroke
6. Breast Cancer
7. Lung Cancer
8. Malaria
9. Dengue
10. Typhoid
11. Hepatitis
12. Pneumonia
13. Hypertension
14. Tuberculosis
15. Parkinson's Disease

---

## 🛠️ Tech Stack

- **Backend:** Python, Flask
- **ML Model:** Random Forest (scikit-learn), 100% accuracy on 15-disease dataset
- **NLP:** Fuzzy symptom matching (fuzzywuzzy)
- **Frontend:** HTML5, CSS3 (Glassmorphism), Vanilla JS
- **Dataset:** Synthetic medical symptom dataset (600 samples/disease)

---

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/loke2511/Medical-Symptom-Chatbot.git
cd Medical-Symptom-Chatbot
```

### 2. Create & Activate Virtual Environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Train the Model
```bash
python train_model.py
```

### 5. Run the App
```bash
python app.py
```

### 6. Open in Browser
```
http://localhost:5001
```

---

## 📁 Project Structure

```
Medical-Symptom-Chatbot/
│
├── app.py                  # Flask application & API routes
├── train_model.py          # ML model training script
├── requirements.txt        # Python dependencies
│
├── chatbot/
│   ├── conversation_manager.py  # Core chatbot logic & dialog
│   ├── symptom_extractor.py     # NLP symptom extraction
│   └── predictor.py             # Disease prediction wrapper
│
├── data/
│   └── dataset_generator.py     # Training data generator (15 diseases)
│
├── models/                      # Saved ML model files (auto-generated)
│   ├── disease_model.pkl
│   ├── label_encoder.pkl
│   └── symptoms_list.pkl
│
├── static/
│   ├── css/style.css            # Premium dark UI styles
│   └── js/chat.js               # Chat interface logic
│
└── templates/
    └── index.html               # Main chat UI template
```

---

## 🧪 Try These Examples

- `"I have fever and headache"` → Asks about chills, sweating, mosquito area → **Malaria/Dengue**
- `"I have chest pain and breathlessness"` → Asks about heart racing → **Heart Disease**
- `"polyuria and blurred vision"` → Asks about hunger, weight loss → **Diabetes**
- `"I have a cough for 3 weeks"` → Asks about blood in sputum → **Tuberculosis/Lung Cancer**
- `"stomach pain and yellow skin"` → Asks about dark urine → **Hepatitis/Liver Disease**

---

## ⚠️ Disclaimer

MedBot is an **AI pre-screening tool only**. It does **NOT** replace professional medical diagnosis. Always consult a qualified doctor for proper medical advice.

---

## 👨‍💻 Author

**Lokesh** — Developed as part of an AI + Data Science project.

---

## 📄 License

MIT License — Free to use and modify.
