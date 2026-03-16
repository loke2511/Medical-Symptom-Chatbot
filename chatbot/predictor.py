"""
Disease Predictor - Uses trained ML model for disease prediction
"""
import os
import sys
import joblib
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

class DiseasePredictor:
    def __init__(self):
        self.model = None
        self.label_encoder = None
        self.symptoms_list = None
        self._load_model()
    
    def _load_model(self):
        model_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'models', 'disease_model.pkl')
        le_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'models', 'label_encoder.pkl')
        symptoms_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'models', 'symptoms_list.pkl')
        
        if os.path.exists(model_path):
            self.model = joblib.load(model_path)
            self.label_encoder = joblib.load(le_path)
            self.symptoms_list = joblib.load(symptoms_path)
        else:
            raise FileNotFoundError("Model not found. Please run train_model.py first.")
    
    def predict(self, detected_symptoms, top_n=3):
        """Predict top N diseases from detected symptoms"""
        if not self.model:
            return []
        
        # Create feature vector
        x = np.zeros(len(self.symptoms_list))
        for symptom in detected_symptoms:
            if symptom in self.symptoms_list:
                idx = self.symptoms_list.index(symptom)
                x[idx] = 1
        
        # Get probabilities
        proba = self.model.predict_proba([x])[0]
        
        # Get top N predictions
        top_indices = np.argsort(proba)[::-1][:top_n]
        
        results = []
        for idx in top_indices:
            disease = self.label_encoder.inverse_transform([idx])[0]
            confidence = round(proba[idx] * 100, 1)
            if confidence > 1.0:  # Only include meaningful predictions
                results.append({
                    'disease': disease,
                    'confidence': confidence
                })
        
        return results
