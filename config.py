import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    BASE_DIR = BASE_DIR
    SECRET_KEY = os.environ.get('SECRET_KEY', 'sustainable-svm-capstone-key-2026-secure')
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        'DATABASE_URL', 
        f"sqlite:///{os.path.join(BASE_DIR, 'instance', 'database.db')}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Upload and Report Directories
    UPLOAD_FOLDER = os.path.join(BASE_DIR, 'static', 'uploads')
    REPORTS_FOLDER = os.path.join(BASE_DIR, 'reports')
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16 MB max upload
    
    # ML Model Artifacts
    MODEL_DIR = os.path.join(BASE_DIR, 'models')
    SVM_MODEL_PATH = os.path.join(MODEL_DIR, 'svm_model.pkl')
    SCALER_PATH = os.path.join(MODEL_DIR, 'scaler.pkl')
    ENCODER_PATH = os.path.join(MODEL_DIR, 'encoder.pkl')
    DATASET_PATH = os.path.join(BASE_DIR, 'dataset', 'product_dataset.csv')

