"""
Intelligent Product Life-Cycle Analysis and Sustainable Recommendation System
User Dashboard and Sustainability Analytics Routes
"""
import json
from collections import Counter
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from database import db, Product, Prediction, Recommendation, Report, User
from routes.auth import login_required
from ml.preprocessing import CATEGORIES, TARGET_CLASSES

user_bp = Blueprint('user', __name__)

@user_bp.route('/dashboard')
@login_required
def dashboard():
    user_id = session['user_id']
    user = db.session.get(User, user_id)
    
    # Query all products for this user
    products = Product.query.filter_by(user_id=user_id).order_by(Product.created_at.desc()).all()
    total_analyzed = len(products)
    
    # Class counts
    class_counts = {'Repairable': 0, 'Reusable': 0, 'Resalable': 0, 'Recyclable': 0}
    sustainability_scores = []
    category_counts = {c: 0 for c in CATEGORIES}
    
    for p in products:
        if p.category in category_counts:
            category_counts[p.category] += 1
        if p.prediction:
            p_class = p.prediction.predicted_class
            if p_class in class_counts:
                class_counts[p_class] += 1
            if p.prediction.sustainability_score is not None:
                sustainability_scores.append(p.prediction.sustainability_score)
                
    avg_sustainability = (
        round(sum(sustainability_scores) / len(sustainability_scores), 1)
        if sustainability_scores else 0.0
    )
    
    recent_products = products[:6]
    
    # Chart data JSON
    chart_category_labels = list(category_counts.keys())
    chart_category_data = list(category_counts.values())
    
    chart_recommendation_labels = list(class_counts.keys())
    chart_recommendation_data = list(class_counts.values())
    
    return render_template(
        'dashboard.html',
        user=user,
        total_analyzed=total_analyzed,
        repairable_count=class_counts['Repairable'],
        reusable_count=class_counts['Reusable'],
        resalable_count=class_counts['Resalable'],
        recyclable_count=class_counts['Recyclable'],
        avg_sustainability=avg_sustainability,
        recent_products=recent_products,
        chart_category_labels=json.dumps(chart_category_labels),
        chart_category_data=json.dumps(chart_category_data),
        chart_recommendation_labels=json.dumps(chart_recommendation_labels),
        chart_recommendation_data=json.dumps(chart_recommendation_data)
    )


@user_bp.route('/recommendations')
@login_required
def recommendations():
    user_id = session['user_id']
    products = Product.query.filter_by(user_id=user_id).order_by(Product.created_at.desc()).all()
    
    items = []
    for p in products:
        rec_rec = Recommendation.query.filter_by(product_id=p.id).first()
        details = json.loads(rec_rec.recommendation_details) if rec_rec else {}
        items.append({
            'product': p,
            'prediction': p.prediction,
            'details': details
        })
        
    return render_template('recommendations.html', items=items)


@user_bp.route('/sustainability')
@login_required
def sustainability():
    user_id = session['user_id']
    products = Product.query.filter_by(user_id=user_id).all()
    
    total = len(products)
    if total == 0:
        stats = {
            'total': 0,
            'avg_condition': 0.0,
            'avg_repairability': 0.0,
            'avg_reusability': 0.0,
            'avg_sustainability': 0.0,
            'total_life_extension': 0.0,
            'total_co2_offset': 0.0,
            'avg_waste_reduction': 0.0
        }
    else:
        cond_scores = [p.prediction.condition_score for p in products if p.prediction and p.prediction.condition_score]
        rep_scores = [p.prediction.repairability_score for p in products if p.prediction and p.prediction.repairability_score]
        reu_scores = [p.prediction.reusability_score for p in products if p.prediction and p.prediction.reusability_score]
        sust_scores = [p.prediction.sustainability_score for p in products if p.prediction and p.prediction.sustainability_score]
        life_ext = [p.prediction.life_extension_years for p in products if p.prediction and p.prediction.life_extension_years]
        co2_off = [p.prediction.co2_offset_kg for p in products if p.prediction and p.prediction.co2_offset_kg]
        waste_red = [p.prediction.waste_reduction_pct for p in products if p.prediction and p.prediction.waste_reduction_pct]
        
        stats = {
            'total': total,
            'avg_condition': round(sum(cond_scores) / len(cond_scores), 1) if cond_scores else 0.0,
            'avg_repairability': round(sum(rep_scores) / len(rep_scores), 1) if rep_scores else 0.0,
            'avg_reusability': round(sum(reu_scores) / len(reu_scores), 1) if reu_scores else 0.0,
            'avg_sustainability': round(sum(sust_scores) / len(sust_scores), 1) if sust_scores else 0.0,
            'total_life_extension': round(sum(life_ext), 1) if life_ext else 0.0,
            'total_co2_offset': round(sum(co2_off), 1) if co2_off else 0.0,
            'avg_waste_reduction': round(sum(waste_red) / len(waste_red), 1) if waste_red else 0.0
        }
        
    return render_template('sustainability.html', stats=stats, products=products)


@user_bp.route('/history')
@login_required
def history():
    user_id = session['user_id']
    search_q = request.args.get('q', '').strip()
    status_filter = request.args.get('status', '').strip()
    
    query = Product.query.filter_by(user_id=user_id)
    if search_q:
        query = query.filter(Product.product_name.ilike(f'%{search_q}%'))
        
    products = query.order_by(Product.created_at.desc()).all()
    if status_filter:
        products = [p for p in products if p.prediction and p.prediction.predicted_class == status_filter]
        
    return render_template('history.html', products=products, search_q=search_q, status_filter=status_filter)


@user_bp.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    user = db.session.get(User, session['user_id'])
    
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        current_password = request.form.get('current_password', '')
        new_password = request.form.get('new_password', '')
        confirm_password = request.form.get('confirm_password', '')
        
        if not name:
            flash('Name cannot be empty.', 'danger')
            return render_template('profile.html', user=user)
            
        user.name = name
        session['user_name'] = name
        
        if current_password or new_password:
            if not user.check_password(current_password):
                flash('Incorrect current password.', 'danger')
                return render_template('profile.html', user=user)
            if len(new_password) < 6:
                flash('New password must be at least 6 characters.', 'danger')
                return render_template('profile.html', user=user)
            if new_password != confirm_password:
                flash('New passwords do not match.', 'danger')
                return render_template('profile.html', user=user)
            user.set_password(new_password)
            flash('Password updated successfully!', 'success')
            
        try:
            db.session.commit()
            flash('Profile updated successfully!', 'success')
        except Exception as e:
            db.session.rollback()
            flash(f'Update failed: {str(e)}', 'danger')
            
    return render_template('profile.html', user=user)
