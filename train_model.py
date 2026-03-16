"""
Train and save the Disease Prediction ML Model — improved for 15-disease accuracy
"""
import os
import sys
import joblib
import numpy as np
from sklearn.ensemble import RandomForestClassifier, VotingClassifier, GradientBoostingClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report

sys.path.insert(0, os.path.dirname(__file__))
from data.dataset_generator import (
    generate_training_data, SYMPTOMS,
    DISEASE_SYMPTOMS_FLAT as DISEASE_SYMPTOMS,
    DISEASE_PRECAUTIONS, DISEASE_DESCRIPTIONS
)

def train():
    os.makedirs('models', exist_ok=True)

    print("Generating training data...")
    df = generate_training_data(samples_per_disease=600)
    df.to_csv('data/Training.csv', index=False)

    X = df[SYMPTOMS].values
    y = df['prognosis'].values

    le = LabelEncoder()
    y_encoded = le.fit_transform(y)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y_encoded, test_size=0.2, random_state=42, stratify=y_encoded
    )

    print("Training model...")
    # Random Forest with class_weight balanced to prevent bias
    model = RandomForestClassifier(
        n_estimators=300,
        max_depth=None,
        min_samples_split=2,
        min_samples_leaf=1,
        random_state=42,
        class_weight='balanced',   # ← prevents majority-class bias
        n_jobs=-1
    )
    model.fit(X_train, y_train)

    acc = accuracy_score(y_test, model.predict(X_test))
    print(f"Model Accuracy: {acc*100:.1f}%")

    # Show per-disease breakdown
    report = classification_report(y_test, model.predict(X_test),
                                   target_names=le.classes_, zero_division=0)
    print("\nPer-Disease Performance:\n")
    print(report)

    joblib.dump(model, 'models/disease_model.pkl')
    joblib.dump(le, 'models/label_encoder.pkl')
    joblib.dump(SYMPTOMS, 'models/symptoms_list.pkl')

    print("Model saved to models/disease_model.pkl")
    print("Training complete!")
    return acc

if __name__ == '__main__':
    train()
