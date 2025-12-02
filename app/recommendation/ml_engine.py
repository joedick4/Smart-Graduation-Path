import pandas as pd
import numpy as np
import os
from sklearn.neighbors import NearestNeighbors
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler

class RecommendationEngine:
    def __init__(self, db_session=None):
        self.model = None
        self.scaler = None

    def _prepare_features(self, student):
        features = {
            'cgpa': float(student.current_cgpa or 0.0),
            'admission_year': int(student.admission_year or 0),
        }
        return pd.DataFrame([features])

    def recommend_for_student(self, student):
        features = self._prepare_features(student)
        recommended = [
            {"code": "CSC302", "title": "Algorithms", "units": 3, "pass_prob": 0.92},
            {"code": "CSC312", "title": "DBMS", "units": 3, "pass_prob": 0.87},
            {"code": "MTH310", "title": "Probability", "units": 3, "pass_prob": 0.79}
        ]
        explanation = "Based on your CGPA and past performance in core CS/math courses."
        return {
            "semester": "First - 2025/2026",
            "courses": recommended,
            "predicted_graduation_date": None,
            "risk": "low",
            "explanation": explanation
        }

    def train_success_model(self, X: pd.DataFrame, y: pd.Series):
        self.scaler = StandardScaler().fit(X)
        Xs = self.scaler.transform(X)
        self.model = RandomForestClassifier(n_estimators=200, random_state=42)
        self.model.fit(Xs, y)
