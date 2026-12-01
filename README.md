# INTELLIGENT PRODUCT LIFE-CYCLE ANALYSIS AND SUSTAINABLE RECOMMENDATION SYSTEM USING SVM

[![Python](https://img.shields.io/badge/Python-3.12-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.1-black.svg)](https://flask.palletsprojects.com/)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-SVM-orange.svg)](https://scikit-learn.org/)
[![SQLite](https://img.shields.io/badge/Database-SQLite-lightgrey.svg)](https://sqlite.org/)
[![License](https://img.shields.io/badge/License-Academic-green.svg)]()

> A full-stack, machine learning-driven web platform designed for circular economy optimization. Powered by a multi-class Support Vector Machine (SVM) with an RBF kernel, this system analyzes consumer goods across 8 categories and classifies them into optimal circular pathways: **Reusable**, **Repairable**, **Resalable**, or **Recyclable**, providing dynamic maintenance protocols, resale price valuations, repurposing blueprints, and publication-grade PDF sustainability reports.

---

## 1. System Architecture & Modules

```
                             [ User Product Submission ]
                                         │
                                         ▼
                   ┌───────────────────────────────────────────┐
                   │        Feature Preprocessing Engine       │
                   │ (Ordinal Vectorization & StandardScaler)  │
                   └─────────────────────┬─────────────────────┘
                                         │
                                         ▼
                   ┌───────────────────────────────────────────┐
                   │    MODULE 1: Scikit-learn SVM (RBF)       │
                   │  - Hyperplane Decision Score: f(x)        │
                   │  - Platt-Calibrated Probability (%)       │
                   └─────────────────────┬─────────────────────┘
                                         │
                                         ▼
            ┌────────────────────────────┴────────────────────────────┐
            ▼                                                         ▼
┌────────────────────────────────────────┐ ┌────────────────────────────────────────┐
│  MODULE 2: Dynamic Recommendation      │ │ MODULE 3: Sustainability Evaluation    │
│  - Repair Diagnostics & Cost Est.      │ │  - Product Condition Score (0-100)     │
│  - Repurposing / Upcycling Blueprints  │ │  - Repairability & Reusability Scores  │
│  - Resale Valuations & Prep Tips       │ │  - Estimated Life Extension (Years)    │
│  - Certified E-Waste Recovery Guidance │ │  - Landfill Waste Diverted (%)         │
│                                        │ │  - Avoided Carbon Footprint (kg CO2e)  │
└───────────────────┬────────────────────┘ └───────────────────┬────────────────────┘
                    │                                          │
                    └────────────────────┬─────────────────────┘
                                         │
                                         ▼
                   ┌───────────────────────────────────────────┐
                   │    SQLite Relational Database Storage     │
                   │  (Users, Products, Predictions, Reports)  │
                   └─────────────────────┬─────────────────────┘
                                         │
                                         ▼
                   ┌───────────────────────────────────────────┐
                   │ Presentation & Reporting Layer            │
                   │ - Responsive Bootstrap 5 & Chart.js       │
                   │ - Automated ReportLab PDF Certificate     │
                   │ - Role-Based User & Admin Dashboards      │
                   └───────────────────────────────────────────┘
```

---

## 2. Key Features

- **Module 1: SVM Machine Learning Engine**
  - Trained on 2,500 domain-grounded records with 17 engineered features.
  - Achieves **92.20% Test Accuracy** with balanced precision and recall.
  - Clearly reports both **Raw Decision Score** (hyperplane geometric distance) and **Calibrated Probability** (Platt sigmoid scaling).
  - Generates automated confusion matrix visualizations (`static/images/confusion_matrix.png`).

- **Module 2: AI-Driven Circular Recommendation Engine**
  - **Repair:** Diagnostic action plans, maintenance routines, repair feasibility checks, and estimated restoration costs.
  - **Reuse:** Creative upcycling ideas (e.g., phones into IoT cameras, laptops into Linux servers).
  - **Resale:** Secondary market price range calculation based on depreciation and condition, with sales preparation tips.
  - **Recycling:** Certified e-waste protocols (R2/e-Stewards), hazardous material warnings (lithium-ion batteries), and recoverable critical metals.

- **Module 3: Sustainability Impact Evaluation & PDF Reporting**
  - Calculates Condition Score, Repairability Score, Reusability Score, Life Extension (Years), Landfill Diversion Rate (%), and Avoided Carbon Emissions (kg CO2e).
  - One-click publication-grade **PDF Sustainability Audit Reports** generated via ReportLab.

- **Dual Role Dashboards**
  - **User Dashboard:** 6 Dynamic database KPI widgets, Chart.js Category Donut Chart, Strategy Bar Chart, Recent Analyses list, and full history audit log.
  - **Admin Dashboard:** System-wide user and asset moderation, user role toggling (Admin/User), model performance monitoring, and live one-click SVM model retraining.

---

## 3. Technology Stack

- **Frontend:** HTML5, CSS3, JavaScript, Bootstrap 5.3, Bootstrap Icons, Chart.js 4.4
- **Backend:** Python 3.12, Flask 3.1, Flask-SQLAlchemy 3.1, Werkzeug
- **Machine Learning:** Scikit-learn 1.9, Support Vector Machines (SVC), Pandas 3.1, NumPy 2.4, Joblib, Matplotlib
- **Database:** SQLite 3
- **Document Generation:** ReportLab 5.0 (vector PDF generation)

---

## 4. Project Directory Structure

```
mobilecomputingimplimentation/
│
├── app.py                     # Main Flask application factory & public routes
├── config.py                  # Environment and application configuration
├── database.py                # SQLAlchemy relational models & automatic seeder
├── train_model.py             # SVM dataset generation, training & evaluation script
├── test_app.py                # Automated unit and integration test suite
├── requirements.txt           # Project dependencies
├── README.md                  # Comprehensive documentation
│
├── models/                    # Serialized Machine Learning Artifacts
│   ├── svm_model.pkl          # Trained Scikit-learn SVC model
│   ├── scaler.pkl             # Fitted StandardScaler
│   └── encoder.pkl            # Model metadata, feature names & accuracy
│
├── ml/                        # Machine Learning Pipeline Modules
│   ├── __init__.py
│   ├── preprocessing.py       # Ordinal mapping, scaling & feature extraction
│   ├── prediction.py          # SVM inference, decision score & probability engine
│   └── recommendation.py      # Circular economy recommendation engine
│
├── routes/                    # Flask Application Route Blueprints
│   ├── __init__.py
│   ├── auth.py                # Registration, login, logout & session management
│   ├── products.py            # Product analysis form, result page, my products
│   ├── user.py                # User dashboard, sustainability stats, history
│   ├── admin.py               # Admin dashboard, user & product management
│   └── reports.py             # ReportLab PDF report generation & download
│
├── dataset/                   # Dataset Directory
│   └── product_dataset.csv    # 2,500 record circular product lifecycle dataset
│
├── templates/                 # Jinja2 HTML5 Templates
│   ├── base.html              # Core navigation, alerts & footer layout
│   ├── index.html             # Homepage with hero, modules & statistics
│   ├── about.html             # Project details, SVM math & confusion matrix
│   ├── how_it_works.html      # 6-step sequential circular workflow
│   ├── login.html             # Login with demo quick-fill credentials
│   ├── register.html          # Registration form with validation
│   ├── dashboard.html         # User dashboard with widgets & Chart.js
│   ├── analyze_product.html   # Product analysis input form with presets
│   ├── analysis_result.html   # Comprehensive result page with action plans
│   ├── my_products.html       # Filterable user product management
│   ├── recommendations.html   # All recommendations portfolio
│   ├── sustainability.html    # Sustainability scorecard & environmental audit
│   ├── history.html           # Chronological analysis history log
│   ├── profile.html           # User profile & password update
│   └── admin/                 # Administrative Templates
│       ├── base_admin.html    # Admin console sidebar layout
│       ├── dashboard.html     # Admin KPIs, model status & charts
│       ├── users.html         # User account management & role toggle
│       ├── products.html      # Global product moderation table
│       └── reports.html       # Repository of generated PDF reports
│
├── static/                    # Static Assets
│   ├── css/
│   │   └── style.css          # Custom green/navy sustainability theme
│   ├── js/
│   │   └── script.js          # Client-side validation & utilities
│   ├── images/
│   │   └── confusion_matrix.png # Generated SVM confusion matrix visualization
│   └── uploads/
│
├── reports/                   # Generated PDF Sustainability Reports
└── instance/
    └── database.db            # SQLite Database instance
```

---

## 5. Installation and Setup Instructions

### Prerequisites
- Python 3.10+ (Python 3.12 recommended)
- `pip` package manager

### Step 1: Clone or Navigate to the Workspace
```powershell
cd "c:\Users\NITHISH KUMAR\Downloads\mobilecomputingimplimentation"
```

### Step 2: Install Required Dependencies
```powershell
pip install -r requirements.txt
```

### Step 3: Train or Retrain the Machine Learning Model
The repository includes pre-trained model artifacts, but you can retrain the SVM model at any time with:
```powershell
python train_model.py
```
*This will generate `dataset/product_dataset.csv`, train the SVM classifier, output evaluation metrics (92.2% accuracy), save `models/svm_model.pkl`, and export `static/images/confusion_matrix.png`.*

### Step 4: Run the Automated Test Suite
```powershell
python test_app.py
```
*All 7 unit and integration tests should pass (`OK`).*

### Step 5: Start the Web Application
```powershell
python app.py
```
Open your web browser and visit: **`http://127.0.0.1:5000`**

---

## 6. Default Demo Accounts

For demonstration during presentations, the system automatically initializes two pre-configured accounts:

| Role | Email | Password | Access Level |
| :--- | :--- | :--- | :--- |
| **System Administrator** | `admin@sustainable.ai` | `Admin@2026` | Full administrative privileges, user management, product moderation, model retraining |
| **Standard User** | `user@sustainable.ai` | `User@2026` | Personal dashboard, product analysis, recommendations, PDF reports, history |

> **Convenience Feature:** On the Login page (`/login`), click the **"Admin Demo"** or **"User Demo"** button to automatically populate credentials. You can also register any new account on the Registration page.

---

## 7. Product Lifecycle Classes

| Class | Criteria & Description | Key Recommendations |
| :--- | :--- | :--- |
| **Resalable** | Fully functional, Excellent or Good condition, low damage, high residual value. | Fair market valuation, online marketplace recommendations, factory wipe & cosmetic preparation. |
| **Reusable** | Fully or partially functional, older age or lower residual value, easily repurposable. | Alternative workflows (e.g. security cam, home server, educational donation, modular storage). |
| **Repairable** | Minor to moderate defects, high or medium repairability, economically viable restoration. | Specific component fixes (battery, screen, capacitors), maintenance tips, and life extension audit. |
| **Recyclable** | Severe damage, non-functional, obsolete age, or low repairability. | Certified R2/e-Stewards recycling centers, toxic material handling, precious metal recovery. |

---

## 8. Academic Capstone Highlights

- **Real Machine Learning Pipeline:** Uses an actual Scikit-learn `SVC(kernel='rbf', probability=True)` classifier, not hardcoded dummy rules or random values.
- **Dynamic Database Operations:** All metrics on the dashboard, user pages, and admin console are queried live from the SQLite database.
- **Mathematical Transparency:** Distinguishes raw SVM hyperplane distance ($f(x)$ decision score) from calibrated logistic sigmoid probability.
- **Publication-Grade PDF Generation:** Produces clean, professional certificates formatted with ReportLab.
- **Zero Broken Links:** All navigation elements, buttons, and endpoints are tested and operational.
