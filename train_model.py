"""
Intelligent Product Life-Cycle Analysis and Sustainable Recommendation System
SVM Model Training and Dataset Generation Script
"""
import os
import random
import numpy as np
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

from config import Config
from ml.preprocessing import (
    CATEGORIES, CONDITIONS, DAMAGE_LEVELS, FUNCTIONAL_STATUSES,
    REPAIRABILITIES, USAGE_FREQUENCIES, TARGET_CLASSES,
    extract_raw_features, get_feature_names
)

# Product name templates by category for realistic dataset generation
SAMPLE_PRODUCT_NAMES = {
    'Electronics': [
        'Sony WH-1000XM4 Headphones', 'Bose SoundLink Speaker', 'Yamaha 5.1 AV Receiver',
        'Canon EOS 80D DSLR', 'Nintendo Switch Console', 'Anker PowerHouse Battery Station',
        'Logitech MX Master 3 Mouse', 'GoPro HERO 9 Action Cam', 'Kindle Paperwhite E-reader'
    ],
    'Mobile Phones': [
        'Apple iPhone 12 Pro', 'Samsung Galaxy S21 Ultra', 'Google Pixel 6 Pro',
        'OnePlus 9 Pro 5G', 'Xiaomi Mi 11 Ultra', 'Motorola Edge 30',
        'Apple iPhone SE (2020)', 'Samsung Galaxy A52', 'Nothing Phone (1)'
    ],
    'Laptops': [
        'Dell XPS 13 9310', 'Apple MacBook Pro 14 M1', 'Lenovo ThinkPad X1 Carbon',
        'HP Spectre x360', 'Asus ROG Zephyrus G14', 'Acer Swift 3 Laptop',
        'Microsoft Surface Laptop 4', 'Apple MacBook Air M1', 'Razer Blade 15'
    ],
    'Home Appliances': [
        'Dyson V11 Cordless Vacuum', 'Whirlpool Front Load Washer', 'LG Smart French Door Refrigerator',
        'Ninja Professional Blender', 'Breville Barista Express Espresso Machine', 'Philips Air Fryer XXL',
        'iRobot Roomba i7+ Robot Vacuum', 'KitchenAid Stand Mixer', 'Bosch Serie 6 Dishwasher'
    ],
    'Furniture': [
        'Herman Miller Aeron Chair', 'Solid Oak Dining Table', 'IKEA Kivik 3-Seat Sofa',
        'West Elm Mid-Century Bookshelf', 'Steelcase Gesture Ergonomic Chair', 'Teak Wood Coffee Table',
        'King Size Platform Bed Frame', 'Restoration Hardware Leather Armchair', 'Adjustable Standing Desk'
    ],
    'Clothing': [
        'Patagonia Torrentshell Jacket', "Levi's 501 Original Fit Jeans", 'The North Face Nuptse Puffer',
        'Barbour Waxed Heritage Jacket', 'Lululemon Align Yoga Leggings', 'Woolrich Arctic Parka',
        'Ralph Lauren Oxford Shirt', 'AllSaints Leather Biker Jacket', 'Merino Wool Crewneck Sweater'
    ],
    'Accessories': [
        'Seiko 5 Automatic Watch', 'Ray-Ban Wayfarer Sunglasses', 'Tumi Alpha 3 Briefcase',
        'Bellroy Leather Slim Sleeve Wallet', 'Omega Seamaster Vintage Watch', 'Coach Leather Tote Bag',
        'Peak Design Everyday Backpack', 'Persol 714 Folding Sunglasses', 'Montblanc Meisterstück Pen'
    ],
    'Other': [
        'Trek Marlin 7 Mountain Bike', 'DeWalt 20V Max Cordless Drill Kit', 'Fender Stratocaster Electric Guitar',
        'Weber Genesis II Gas Grill', 'Yeti Tundra 45 Cooler', 'Camping Tent 4-Person Waterproof',
        'Yamaha Acoustic Guitar', 'Makita Rotary Hammer Drill', 'Peloton Stationary Exercise Bike'
    ]
}

def generate_synthetic_dataset(num_samples=2200):
    """
    Generates a realistic, domain-grounded synthetic dataset for circular
    product lifecycle classification.
    """
    random.seed(42)
    np.random.seed(42)
    
    rows = []
    
    for _ in range(num_samples):
        cat = random.choice(CATEGORIES)
        p_name = random.choice(SAMPLE_PRODUCT_NAMES[cat])
        
        # Price ranges by category
        price_ranges = {
            'Electronics': (40, 800),
            'Mobile Phones': (150, 1400),
            'Laptops': (300, 2500),
            'Home Appliances': (80, 1800),
            'Furniture': (100, 1600),
            'Clothing': (30, 450),
            'Accessories': (25, 600),
            'Other': (50, 1200)
        }
        min_p, max_p = price_ranges[cat]
        orig_price = round(random.uniform(min_p, max_p), 2)
        
        # Age distribution
        age = round(max(0.2, random.expovariate(1 / 3.5)), 1)
        age = min(age, 15.0)
        
        # Base condition correlated with age
        if age < 1.5:
            cond_weights = [0.02, 0.05, 0.15, 0.45, 0.33]
        elif age < 4.0:
            cond_weights = [0.08, 0.15, 0.38, 0.29, 0.10]
        elif age < 7.0:
            cond_weights = [0.18, 0.32, 0.35, 0.12, 0.03]
        else:
            cond_weights = [0.35, 0.40, 0.20, 0.04, 0.01]
            
        condition = random.choices(CONDITIONS, weights=cond_weights)[0]
        
        # Damage level correlated with condition
        if condition in ['Excellent', 'Good']:
            damage_weights = [0.70, 0.25, 0.05, 0.00]
        elif condition == 'Average':
            damage_weights = [0.15, 0.55, 0.25, 0.05]
        elif condition == 'Poor':
            damage_weights = [0.05, 0.25, 0.50, 0.20]
        else:  # Damaged
            damage_weights = [0.00, 0.05, 0.35, 0.60]
            
        damage = random.choices(DAMAGE_LEVELS, weights=damage_weights)[0]
        
        # Functional status correlated with damage & condition
        if damage == 'Severe':
            func_weights = [0.70, 0.25, 0.05]
        elif damage == 'Moderate':
            func_weights = [0.25, 0.55, 0.20]
        elif damage == 'Minor':
            func_weights = [0.05, 0.30, 0.65]
        else:
            func_weights = [0.01, 0.05, 0.94]
            
        functional = random.choices(FUNCTIONAL_STATUSES, weights=func_weights)[0]
        
        # Repairability based on category and damage
        if cat in ['Clothing', 'Accessories'] and damage == 'Severe':
            repair_weights = [0.45, 0.35, 0.15, 0.05]
        elif cat in ['Home Appliances', 'Laptops', 'Furniture']:
            repair_weights = [0.05, 0.15, 0.45, 0.35]
        else:
            repair_weights = [0.15, 0.25, 0.35, 0.25]
            
        repairability = random.choices(REPAIRABILITIES, weights=repair_weights)[0]
        usage = random.choice(USAGE_FREQUENCIES)
        
        # Market value calculated with depreciation
        annual_depreciation = 0.18
        deprec_factor = (1.0 - annual_depreciation) ** age
        cond_mult = {'Damaged': 0.12, 'Poor': 0.30, 'Average': 0.60, 'Good': 0.85, 'Excellent': 1.0}
        base_market = orig_price * deprec_factor * cond_mult[condition]
        market_val = round(max(5.0, base_market + random.uniform(-10, 15)), 2)
        market_val = min(market_val, orig_price)
        
        # Determine Ground Truth Lifecycle Action (with slight probabilistic boundary realism)
        # 1. Recyclable: severe irreparable damage, obsolete age, or non-functional + not repairable
        if (damage == 'Severe' and functional == 'Not Functional') or \
           (repairability == 'Not Repairable' and functional == 'Not Functional') or \
           (age > 9.0 and condition in ['Damaged', 'Poor'] and damage in ['Moderate', 'Severe']):
            action = 'Recyclable'
            
        # 2. Resalable: young to moderate age, good to excellent condition, fully functional, strong residual value
        elif functional == 'Fully Functional' and condition in ['Excellent', 'Good'] and \
             damage in ['None', 'Minor'] and (market_val / orig_price >= 0.28) and age <= 4.5:
            action = 'Resalable'
            
        # 3. Repairable: partially/not functional, or damaged, but high/medium repairability
        elif repairability in ['High', 'Medium'] and \
             (functional in ['Partially Functional', 'Not Functional'] or damage in ['Moderate', 'Minor']) and \
             condition != 'Excellent' and age <= 8.0:
            action = 'Repairable'
            
        # 4. Reusable: functional or minor flaws, older or lower resale value, easily repurposable
        elif functional in ['Fully Functional', 'Partially Functional'] and \
             condition in ['Good', 'Average', 'Poor'] and damage != 'Severe':
            action = 'Reusable'
            
        else:
            action = 'Recyclable'
            
        # Inject realistic noise (< 4% random transition) to avoid overfitting
        if random.random() < 0.035:
            action = random.choice(TARGET_CLASSES)
            
        rows.append({
            'product_name': p_name,
            'category': cat,
            'age': age,
            'condition': condition,
            'damage_level': damage,
            'functional_status': functional,
            'repairability': repairability,
            'usage_frequency': usage,
            'original_price': orig_price,
            'market_value': market_val,
            'lifecycle_action': action
        })
        
    df = pd.DataFrame(rows)
    return df


def train_svm_pipeline():
    """
    Executes the complete machine learning workflow:
    1. Loads or generates synthetic dataset.
    2. Encodes and extracts features.
    3. Fits StandardScaler.
    4. Trains Support Vector Classifier (SVC) with RBF kernel and Platt scaling.
    5. Evaluates model and plots confusion matrix.
    6. Saves model artifacts using Joblib.
    """
    print("=" * 70)
    print("STEP 1: Generating and Preparing Product Lifecycle Dataset")
    print("=" * 70)
    
    os.makedirs(os.path.dirname(Config.DATASET_PATH), exist_ok=True)
    os.makedirs(Config.MODEL_DIR, exist_ok=True)
    os.makedirs(os.path.join(Config.BASE_DIR, 'static', 'images'), exist_ok=True)
    
    df = generate_synthetic_dataset(num_samples=2500)
    df.to_csv(Config.DATASET_PATH, index=False)
    print(f"Dataset successfully created and saved to: {Config.DATASET_PATH}")
    print(f"Total samples: {len(df)}")
    print("Class distribution:\n", df['lifecycle_action'].value_counts())
    
    # Feature Extraction
    print("\n" + "=" * 70)
    print("STEP 2: Feature Engineering and Vectorization")
    print("=" * 70)
    
    X_list = []
    y_list = []
    for _, row in df.iterrows():
        p_dict = row.to_dict()
        feat = extract_raw_features(p_dict)
        X_list.append(feat)
        y_list.append(row['lifecycle_action'])
        
    X = np.array(X_list)
    y = np.array(y_list)
    
    print(f"Feature matrix shape: {X.shape}")
    feature_names = get_feature_names()
    print(f"Total features: {len(feature_names)}")
    
    # Stratified Train/Test Split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )
    print(f"Training set: {X_train.shape[0]} samples | Testing set: {X_test.shape[0]} samples")
    
    # Feature Scaling
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Train SVM Model
    print("\n" + "=" * 70)
    print("STEP 3: Training Support Vector Machine (SVM) Classifier")
    print("=" * 70)
    print("Model Architecture: Scikit-learn SVC(kernel='rbf', C=2.5, gamma='scale', probability=True)")
    
    svm_model = SVC(
        kernel='rbf',
        C=2.5,
        gamma='scale',
        probability=True,
        decision_function_shape='ovr',
        random_state=42
    )
    
    svm_model.fit(X_train_scaled, y_train)
    print("SVM model fitting complete.")
    
    # Evaluation
    print("\n" + "=" * 70)
    print("STEP 4: Model Evaluation and Performance Metrics")
    print("=" * 70)
    
    y_pred = svm_model.predict(X_test_scaled)
    acc = accuracy_score(y_test, y_pred)
    report = classification_report(y_test, y_pred, target_names=TARGET_CLASSES)
    cm = confusion_matrix(y_test, y_pred, labels=TARGET_CLASSES)
    
    print(f"Overall Test Accuracy: {acc * 100:.2f}%\n")
    print("Classification Report:\n", report)
    print("Confusion Matrix:\n", cm)
    
    # Generate and save Confusion Matrix Plot
    fig, ax = plt.subplots(figsize=(7, 6), dpi=150)
    cax = ax.matshow(cm, cmap='Blues')
    fig.colorbar(cax)
    
    ax.set_xticks(range(len(TARGET_CLASSES)))
    ax.set_yticks(range(len(TARGET_CLASSES)))
    ax.set_xticklabels(TARGET_CLASSES, rotation=30, ha='left', fontsize=10, fontweight='bold')
    ax.set_yticklabels(TARGET_CLASSES, fontsize=10, fontweight='bold')
    
    # Annotate cells
    for i in range(len(TARGET_CLASSES)):
        for j in range(len(TARGET_CLASSES)):
            ax.text(j, i, str(cm[i, j]),
                    ha="center", va="center",
                    color="white" if cm[i, j] > cm.max() / 2 else "black",
                    fontsize=12, fontweight='bold')
            
    plt.title(f"SVM Product Lifecycle Confusion Matrix (Accuracy: {acc*100:.1f}%)", pad=20, fontsize=12, fontweight='bold')
    plt.xlabel("Predicted Lifecycle Strategy", fontsize=11, fontweight='bold')
    plt.ylabel("Ground Truth Class", fontsize=11, fontweight='bold')
    plt.tight_layout()
    
    cm_plot_path = os.path.join(Config.BASE_DIR, 'static', 'images', 'confusion_matrix.png')
    plt.savefig(cm_plot_path)
    plt.close()
    print(f"Confusion matrix visualization saved to: {cm_plot_path}")
    
    # Save Artifacts
    print("\n" + "=" * 70)
    print("STEP 5: Serializing Model Artifacts with Joblib")
    print("=" * 70)
    
    joblib.dump(svm_model, Config.SVM_MODEL_PATH)
    joblib.dump(scaler, Config.SCALER_PATH)
    
    metadata = {
        'classes': list(svm_model.classes_),
        'feature_names': feature_names,
        'accuracy': float(acc),
        'report': report,
        'kernel': 'rbf',
        'c_param': 2.5
    }
    joblib.dump(metadata, Config.ENCODER_PATH)
    
    print(f"Model saved to: {Config.SVM_MODEL_PATH}")
    print(f"Scaler saved to: {Config.SCALER_PATH}")
    print(f"Metadata saved to: {Config.ENCODER_PATH}")
    print("All ML artifacts successfully generated and persisted!")
    print("=" * 70)

if __name__ == '__main__':
    train_svm_pipeline()
