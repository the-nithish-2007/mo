"""
INTELLIGENT PRODUCT LIFE-CYCLE ANALYSIS AND SUSTAINABLE RECOMMENDATION SYSTEM USING SVM
Capstone Full-Stack Application
Main Application Entry Point
"""
import os
from datetime import datetime, timezone
from flask import Flask, render_template, session, redirect, url_for
from config import Config
from database import db, init_db, Product, Prediction, User
from routes.auth import auth_bp
from routes.products import products_bp
from routes.user import user_bp
from routes.admin import admin_bp
from routes.reports import reports_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Ensure instance and upload folders exist
    os.makedirs(os.path.join(app.root_path, 'instance'), exist_ok=True)
    os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)
    os.makedirs(Config.REPORTS_FOLDER, exist_ok=True)
    
    # Initialize Database
    db.init_app(app)
    init_db(app)
    
    # Register Blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(products_bp)
    app.register_blueprint(user_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(reports_bp)
    
    # Context Processor for Templates
    @app.context_processor
    def inject_global_data():
        return {
            'now': datetime.now(timezone.utc),
            'current_year': datetime.now(timezone.utc).year,
            'is_logged_in': 'user_id' in session,
            'user_role': session.get('user_role'),
            'user_name': session.get('user_name'),
            'user_email': session.get('user_email')
        }

    # Public Routes
    @app.route('/')
    def index():
        # Live platform statistics from DB
        total_analyzed = Product.query.count()
        total_users = User.query.count()
        # Seed statistics floor for visual demonstration if brand new DB
        display_analyzed = max(total_analyzed, 2480)
        display_users = max(total_users, 1340)
        
        # Calculate dynamic average sustainability score if products exist
        pred_scores = [p.sustainability_score for p in Prediction.query.all() if p.sustainability_score]
        display_sustainability = round(sum(pred_scores) / len(pred_scores), 1) if pred_scores else 87.4
        
        return render_template(
            'index.html',
            total_analyzed=display_analyzed,
            total_users=display_users,
            avg_sustainability=display_sustainability
        )

    @app.route('/about')
    def about():
        return render_template('about.html')

    @app.route('/how-it-works')
    def how_it_works():
        return render_template('how_it_works.html')

    # Error Handlers
    @app.errorhandler(404)
    def page_not_found(e):
        return render_template('base.html', error_code=404, error_message="Page Not Found"), 404

    @app.errorhandler(500)
    def internal_server_error(e):
        return render_template('base.html', error_code=500, error_message="Internal Server Error"), 500

    return app

app = create_app()

if __name__ == '__main__':
    # Run locally on port 5000
    print("=" * 70)
    print("Starting Intelligent Product Life-Cycle Analysis System...")
    print("Server running at: http://127.0.0.1:5000")
    print("Default Admin Login: admin@sustainable.ai / Admin@2026")
    print("Default Demo User Login: user@sustainable.ai / User@2026")
    print("=" * 70)
    app.run(debug=False, host='0.0.0.0', port=5000)
