from datetime import datetime, timezone
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), default='user')  # 'admin' or 'user'
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    
    # Relationships
    products = db.relationship('Product', backref='owner', lazy=True, cascade='all, delete-orphan')
    reports = db.relationship('Report', backref='user', lazy=True, cascade='all, delete-orphan')

    def set_password(self, password):
        self.password = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password, password)

    def is_admin(self):
        return self.role == 'admin'

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'role': self.role,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }


class Product(db.Model):
    __tablename__ = 'products'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    product_name = db.Column(db.String(150), nullable=False)
    category = db.Column(db.String(50), nullable=False)
    age = db.Column(db.Float, nullable=False)  # in years
    condition = db.Column(db.String(50), nullable=False)  # Excellent, Good, Average, Poor, Damaged
    damage_level = db.Column(db.String(50), nullable=False)  # None, Minor, Moderate, Severe
    functional_status = db.Column(db.String(50), nullable=False)  # Fully Functional, Partially Functional, Not Functional
    repairability = db.Column(db.String(50), nullable=False)  # High, Medium, Low, Not Repairable
    usage_frequency = db.Column(db.String(50), nullable=False)  # Daily, Weekly, Monthly, Rarely
    original_price = db.Column(db.Float, nullable=False)
    market_value = db.Column(db.Float, nullable=False)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    
    # Relationships
    prediction = db.relationship('Prediction', backref='product', uselist=False, lazy=True, cascade='all, delete-orphan')
    recommendations = db.relationship('Recommendation', backref='product', lazy=True, cascade='all, delete-orphan')
    reports = db.relationship('Report', backref='product', lazy=True, cascade='all, delete-orphan')

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'product_name': self.product_name,
            'category': self.category,
            'age': self.age,
            'condition': self.condition,
            'damage_level': self.damage_level,
            'functional_status': self.functional_status,
            'repairability': self.repairability,
            'usage_frequency': self.usage_frequency,
            'original_price': self.original_price,
            'market_value': self.market_value,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }


class Prediction(db.Model):
    __tablename__ = 'predictions'
    
    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, db.ForeignKey('products.id', ondelete='CASCADE'), nullable=False)
    predicted_class = db.Column(db.String(50), nullable=False)  # Reusable, Repairable, Resalable, Recyclable
    decision_score = db.Column(db.Float, nullable=True)  # Raw decision score from SVM
    calibrated_probability = db.Column(db.Float, nullable=True)  # Calibrated probability percentage
    sustainability_score = db.Column(db.Float, nullable=False)  # 0 to 100
    
    # Granular sustainability breakdown indicators
    condition_score = db.Column(db.Float, default=0.0)
    reusability_score = db.Column(db.Float, default=0.0)
    repairability_score = db.Column(db.Float, default=0.0)
    life_extension_years = db.Column(db.Float, default=0.0)
    waste_reduction_pct = db.Column(db.Float, default=0.0)
    co2_offset_kg = db.Column(db.Float, default=0.0)
    
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def to_dict(self):
        return {
            'id': self.id,
            'product_id': self.product_id,
            'predicted_class': self.predicted_class,
            'decision_score': round(self.decision_score, 4) if self.decision_score is not None else None,
            'calibrated_probability': round(self.calibrated_probability, 2) if self.calibrated_probability is not None else None,
            'sustainability_score': round(self.sustainability_score, 1),
            'condition_score': round(self.condition_score, 1),
            'reusability_score': round(self.reusability_score, 1),
            'repairability_score': round(self.repairability_score, 1),
            'life_extension_years': round(self.life_extension_years, 1),
            'waste_reduction_pct': round(self.waste_reduction_pct, 1),
            'co2_offset_kg': round(self.co2_offset_kg, 1),
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }


class Recommendation(db.Model):
    __tablename__ = 'recommendations'
    
    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, db.ForeignKey('products.id', ondelete='CASCADE'), nullable=False)
    recommendation_type = db.Column(db.String(50), nullable=False)  # Repair, Reuse, Resale, Recycling
    recommendation_details = db.Column(db.Text, nullable=False)  # JSON or structured formatted text
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def to_dict(self):
        return {
            'id': self.id,
            'product_id': self.product_id,
            'recommendation_type': self.recommendation_type,
            'recommendation_details': self.recommendation_details,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }


class Report(db.Model):
    __tablename__ = 'reports'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey('products.id', ondelete='CASCADE'), nullable=False)
    report_path = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'product_id': self.product_id,
            'report_path': self.report_path,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }


def init_db(app):
    """Initializes tables and seeds default accounts and realistic demo products."""
    import json
    with app.app_context():
        db.create_all()
        # Seed default admin if not existing
        admin = User.query.filter_by(email='admin@sustainable.ai').first()
        if not admin:
            admin = User(
                name='System Administrator',
                email='admin@sustainable.ai',
                role='admin'
            )
            admin.set_password('Admin@2026')
            db.session.add(admin)
            
        # Seed demo user
        demo_user = User.query.filter_by(email='user@sustainable.ai').first()
        if not demo_user:
            demo_user = User(
                name='Green Pioneer User',
                email='user@sustainable.ai',
                role='user'
            )
            demo_user.set_password('User@2026')
            db.session.add(demo_user)
            
        db.session.commit()

        # Seed sample analyzed products for demo user if none exist
        if Product.query.count() == 0:
            from ml.prediction import analyze_product_lifecycle
            sample_items = [
                {
                    'product_name': 'Apple iPhone 12 Pro 128GB',
                    'category': 'Mobile Phones',
                    'age': 2.5,
                    'condition': 'Good',
                    'damage_level': 'Minor',
                    'functional_status': 'Fully Functional',
                    'repairability': 'Medium',
                    'usage_frequency': 'Daily',
                    'original_price': 999.0,
                    'market_value': 480.0
                },
                {
                    'product_name': 'Dell XPS 13 9310 Ultrabook',
                    'category': 'Laptops',
                    'age': 3.2,
                    'condition': 'Average',
                    'damage_level': 'Moderate',
                    'functional_status': 'Partially Functional',
                    'repairability': 'High',
                    'usage_frequency': 'Daily',
                    'original_price': 1499.0,
                    'market_value': 390.0
                },
                {
                    'product_name': 'Sony WH-1000XM4 Noise Canceling Headphones',
                    'category': 'Electronics',
                    'age': 1.8,
                    'condition': 'Excellent',
                    'damage_level': 'None',
                    'functional_status': 'Fully Functional',
                    'repairability': 'Medium',
                    'usage_frequency': 'Daily',
                    'original_price': 349.0,
                    'market_value': 220.0
                },
                {
                    'product_name': 'Whirlpool Front Load Washing Machine',
                    'category': 'Home Appliances',
                    'age': 7.5,
                    'condition': 'Damaged',
                    'damage_level': 'Severe',
                    'functional_status': 'Not Functional',
                    'repairability': 'Low',
                    'usage_frequency': 'Weekly',
                    'original_price': 850.0,
                    'market_value': 45.0
                },
                {
                    'product_name': 'Herman Miller Aeron Office Chair',
                    'category': 'Furniture',
                    'age': 4.0,
                    'condition': 'Good',
                    'damage_level': 'Minor',
                    'functional_status': 'Fully Functional',
                    'repairability': 'High',
                    'usage_frequency': 'Daily',
                    'original_price': 1200.0,
                    'market_value': 650.0
                },
                {
                    'product_name': "Patagonia Torrentshell 3L Rain Jacket",
                    'category': 'Clothing',
                    'age': 3.0,
                    'condition': 'Average',
                    'damage_level': 'Minor',
                    'functional_status': 'Fully Functional',
                    'repairability': 'Medium',
                    'usage_frequency': 'Monthly',
                    'original_price': 179.0,
                    'market_value': 75.0
                }
            ]

            for s in sample_items:
                analysis = analyze_product_lifecycle(s)
                metrics = analysis['metrics']
                
                prod = Product(
                    user_id=demo_user.id,
                    product_name=s['product_name'],
                    category=s['category'],
                    age=s['age'],
                    condition=s['condition'],
                    damage_level=s['damage_level'],
                    functional_status=s['functional_status'],
                    repairability=s['repairability'],
                    usage_frequency=s['usage_frequency'],
                    original_price=s['original_price'],
                    market_value=s['market_value']
                )
                db.session.add(prod)
                db.session.flush()

                pred = Prediction(
                    product_id=prod.id,
                    predicted_class=analysis['predicted_class'],
                    decision_score=analysis['decision_score'],
                    calibrated_probability=analysis['calibrated_probability'],
                    sustainability_score=metrics['sustainability_score'],
                    condition_score=metrics['condition_score'],
                    reusability_score=metrics['reusability_score'],
                    repairability_score=metrics['repairability_score'],
                    life_extension_years=metrics['life_extension_years'],
                    waste_reduction_pct=metrics['waste_reduction_pct'],
                    co2_offset_kg=metrics['co2_offset_kg']
                )
                db.session.add(pred)

                rec = Recommendation(
                    product_id=prod.id,
                    recommendation_type=analysis['predicted_class'],
                    recommendation_details=json.dumps(analysis['recommendations'])
                )
                db.session.add(rec)

            db.session.commit()

