"""
Intelligent Product Life-Cycle Analysis and Sustainable Recommendation System
Feature Preprocessing and Encoding Pipeline
"""
import numpy as np

# Canonical feature definitions
CATEGORIES = [
    'Electronics',
    'Mobile Phones',
    'Laptops',
    'Home Appliances',
    'Furniture',
    'Clothing',
    'Accessories',
    'Other'
]

CONDITIONS = ['Damaged', 'Poor', 'Average', 'Good', 'Excellent']
DAMAGE_LEVELS = ['None', 'Minor', 'Moderate', 'Severe']
FUNCTIONAL_STATUSES = ['Not Functional', 'Partially Functional', 'Fully Functional']
REPAIRABILITIES = ['Not Repairable', 'Low', 'Medium', 'High']
USAGE_FREQUENCIES = ['Rarely', 'Monthly', 'Weekly', 'Daily']

# Ordinal value mappings
CONDITION_MAP = {'Damaged': 1, 'Poor': 2, 'Average': 3, 'Good': 4, 'Excellent': 5}
DAMAGE_MAP = {'None': 0, 'Minor': 1, 'Moderate': 2, 'Severe': 3}
FUNCTIONAL_MAP = {'Not Functional': 0, 'Partially Functional': 1, 'Fully Functional': 2}
REPAIRABILITY_MAP = {'Not Repairable': 0, 'Low': 1, 'Medium': 2, 'High': 3}
USAGE_MAP = {'Rarely': 0, 'Monthly': 1, 'Weekly': 2, 'Daily': 3}

TARGET_CLASSES = ['Reusable', 'Repairable', 'Resalable', 'Recyclable']

def extract_raw_features(product_dict):
    """
    Extracts raw numerical and encoded ordinal features from input dictionary.
    Returns:
        dict of numerical features ready for scaling and one-hot concat.
    """
    category = product_dict.get('category', 'Other')
    age = float(product_dict.get('age', 1.0))
    condition_val = CONDITION_MAP.get(product_dict.get('condition', 'Average'), 3)
    damage_val = DAMAGE_MAP.get(product_dict.get('damage_level', 'Minor'), 1)
    functional_val = FUNCTIONAL_MAP.get(product_dict.get('functional_status', 'Fully Functional'), 2)
    repairability_val = REPAIRABILITY_MAP.get(product_dict.get('repairability', 'Medium'), 2)
    usage_val = USAGE_MAP.get(product_dict.get('usage_frequency', 'Daily'), 3)
    
    orig_price = float(product_dict.get('original_price', 100.0))
    orig_price = max(orig_price, 1.0)
    market_val = float(product_dict.get('market_value', 50.0))
    market_val = max(market_val, 0.0)
    
    value_ratio = min(market_val / orig_price, 1.5)
    
    # One-hot encoded category vector (length 8)
    cat_vector = [1.0 if category == c else 0.0 for c in CATEGORIES]
    
    # Numerical feature vector
    num_features = [
        age,
        condition_val,
        damage_val,
        functional_val,
        repairability_val,
        usage_val,
        orig_price,
        market_val,
        value_ratio
    ]
    
    return np.array(num_features + cat_vector, dtype=np.float64)


def get_feature_names():
    """Returns the ordered list of feature names used in SVM training."""
    num_names = [
        'age',
        'condition_score',
        'damage_score',
        'functional_score',
        'repairability_score',
        'usage_score',
        'original_price',
        'market_value',
        'value_depreciation_ratio'
    ]
    cat_names = [f'cat_{c.lower().replace(" ", "_")}' for c in CATEGORIES]
    return num_names + cat_names
