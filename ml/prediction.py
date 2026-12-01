"""
Intelligent Product Life-Cycle Analysis and Sustainable Recommendation System
SVM Inference and Prediction Engine
"""
import os
import joblib
import numpy as np
from config import Config
from ml.preprocessing import extract_raw_features, TARGET_CLASSES
from ml.recommendation import calculate_sustainability_metrics, generate_recommendations

_model = None
_scaler = None
_metadata = None

def load_ml_artifacts():
    """Lazy loads or reloads serialized model artifacts."""
    global _model, _scaler, _metadata
    if _model is None or _scaler is None:
        if not os.path.exists(Config.SVM_MODEL_PATH) or not os.path.exists(Config.SCALER_PATH):
            raise FileNotFoundError(
                f"Model artifacts not found at {Config.SVM_MODEL_PATH}. "
                "Please run train_model.py first to train the SVM model."
            )
        _model = joblib.load(Config.SVM_MODEL_PATH)
        _scaler = joblib.load(Config.SCALER_PATH)
        if os.path.exists(Config.ENCODER_PATH):
            _metadata = joblib.load(Config.ENCODER_PATH)
    return _model, _scaler, _metadata


def analyze_product_lifecycle(product_dict):
    """
    Main entry point for Module 1, 2, and 3:
    1. Extracts and scales product features.
    2. Runs Scikit-learn SVM classifier.
    3. Calculates decision function score and calibrated probability.
    4. Computes multi-parameter sustainability indicators.
    5. Dynamically synthesizes circular economy recommendations.
    
    Returns:
        Dictionary containing prediction results, scores, metrics, and recommendations.
    """
    model, scaler, metadata = load_ml_artifacts()
    
    # 1. Feature extraction and transformation
    raw_feature_vector = extract_raw_features(product_dict)
    scaled_feature_vector = scaler.transform(raw_feature_vector.reshape(1, -1))
    
    # 2. SVM Classification
    predicted_class = model.predict(scaled_feature_vector)[0]
    
    # 3. Decision function scores & calibrated probabilities
    # Classes in model
    classes = list(model.classes_)
    pred_idx = classes.index(predicted_class)
    
    # Decision function returns distance to separating hyperplanes
    decision_scores = model.decision_function(scaled_feature_vector)[0]
    if isinstance(decision_scores, np.ndarray) and len(decision_scores.shape) > 0 and len(decision_scores) > 1:
        # Multiclass One-vs-Rest or One-vs-One decision score for winning class
        raw_decision_score = float(decision_scores[pred_idx])
        all_decision_scores = {str(cls): round(float(score), 4) for cls, score in zip(classes, decision_scores)}
    else:
        raw_decision_score = float(decision_scores)
        all_decision_scores = {str(predicted_class): round(raw_decision_score, 4)}
        
    # Calibrated probabilities via Platt scaling (probability=True in SVC)
    probabilities = model.predict_proba(scaled_feature_vector)[0]
    calibrated_prob = float(probabilities[pred_idx]) * 100.0
    all_probabilities = {str(cls): round(float(prob) * 100.0, 2) for cls, prob in zip(classes, probabilities)}
    
    # 4. Sustainability & Circular Economy Metrics
    metrics = calculate_sustainability_metrics(product_dict, predicted_class)
    
    # 5. Dynamic Recommendations Generation
    recommendations = generate_recommendations(product_dict, predicted_class, metrics)
    
    return {
        'predicted_class': predicted_class,
        'decision_score': round(raw_decision_score, 4),
        'all_decision_scores': all_decision_scores,
        'calibrated_probability': round(calibrated_prob, 2),
        'all_probabilities': all_probabilities,
        'metrics': metrics,
        'recommendations': recommendations
    }
