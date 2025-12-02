# config.py
import os

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "change-me")
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL",
        "mysql+mysqlconnector://root:password@127.0.0.1:3306/smart_grad_db"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    ML_MODEL_PATH = os.environ.get("ML_MODEL_PATH", "models/ml_model.pkl")
