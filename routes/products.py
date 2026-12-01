"""
Intelligent Product Life-Cycle Analysis and Sustainable Recommendation System
Product Analysis, Lifecycle Prediction, and Product Management Routes
"""
import json
from flask import Blueprint, render_template, request, redirect, url_for, flash, session, abort
from config import Config
from database import db, Product, Prediction, Recommendation, Report, User
from routes.auth import login_required
from ml.prediction import analyze_product_lifecycle
from ml.preprocessing import (
    CATEGORIES, CONDITIONS, DAMAGE_LEVELS, FUNCTIONAL_STATUSES,
    REPAIRABILITIES, USAGE_FREQUENCIES
)

products_bp = Blueprint('products', __name__, url_prefix='/products')

@products_bp.route('/analyze', methods=['GET', 'POST'])
@login_required
def analyze():
    if request.method == 'POST':
        # 1. Form Validation
        product_name = request.form.get('product_name', '').strip()
        category = request.form.get('category', '').strip()
        age_str = request.form.get('age', '').strip()
        condition = request.form.get('condition', '').strip()
        damage_level = request.form.get('damage_level', '').strip()
        functional_status = request.form.get('functional_status', '').strip()
        repairability = request.form.get('repairability', '').strip()
        usage_frequency = request.form.get('usage_frequency', '').strip()
        original_price_str = request.form.get('original_price', '').strip()
        market_value_str = request.form.get('market_value', '').strip()
        
        errors = []
        if not product_name:
            errors.append('Product name is required.')
        if category not in CATEGORIES:
            errors.append('Please select a valid product category.')
        if condition not in CONDITIONS:
            errors.append('Please select a valid product condition.')
        if damage_level not in DAMAGE_LEVELS:
            errors.append('Please select a valid damage level.')
        if functional_status not in FUNCTIONAL_STATUSES:
            errors.append('Please select a valid functional status.')
        if repairability not in REPAIRABILITIES:
            errors.append('Please select a valid repairability grade.')
        if usage_frequency not in USAGE_FREQUENCIES:
            errors.append('Please select a valid usage frequency.')
            
        try:
            age = float(age_str)
            if age < 0 or age > 50:
                errors.append('Age must be between 0 and 50 years.')
        except (ValueError, TypeError):
            errors.append('Age must be a valid numeric value.')
            age = 1.0
            
        try:
            original_price = float(original_price_str)
            if original_price < 0:
                errors.append('Original price must be positive.')
        except (ValueError, TypeError):
            errors.append('Original price must be a valid number.')
            original_price = 100.0
            
        try:
            market_value = float(market_value_str)
            if market_value < 0:
                errors.append('Current market value must be positive.')
        except (ValueError, TypeError):
            errors.append('Market value must be a valid number.')
            market_value = 50.0
            
        if errors:
            for err in errors:
                flash(err, 'danger')
            return render_template(
                'analyze_product.html',
                form_data=request.form,
                categories=CATEGORIES,
                conditions=CONDITIONS,
                damage_levels=DAMAGE_LEVELS,
                functional_statuses=FUNCTIONAL_STATUSES,
                repairabilities=REPAIRABILITIES,
                usage_frequencies=USAGE_FREQUENCIES
            )
            
        # 2. Package product dictionary for ML inference
        product_dict = {
            'product_name': product_name,
            'category': category,
            'age': age,
            'condition': condition,
            'damage_level': damage_level,
            'functional_status': functional_status,
            'repairability': repairability,
            'usage_frequency': usage_frequency,
            'original_price': original_price,
            'market_value': market_value
        }
        
        try:
            # 3. Execute SVM Classification & Recommendation Engine
            analysis_result = analyze_product_lifecycle(product_dict)
            
            # 4. Save Product record in SQLite DB
            product_record = Product(
                user_id=session['user_id'],
                product_name=product_name,
                category=category,
                age=age,
                condition=condition,
                damage_level=damage_level,
                functional_status=functional_status,
                repairability=repairability,
                usage_frequency=usage_frequency,
                original_price=original_price,
                market_value=market_value
            )
            db.session.add(product_record)
            db.session.flush()  # Populates product_record.id
            
            # 5. Save Prediction Record
            metrics = analysis_result['metrics']
            pred_record = Prediction(
                product_id=product_record.id,
                predicted_class=analysis_result['predicted_class'],
                decision_score=analysis_result['decision_score'],
                calibrated_probability=analysis_result['calibrated_probability'],
                sustainability_score=metrics['sustainability_score'],
                condition_score=metrics['condition_score'],
                reusability_score=metrics['reusability_score'],
                repairability_score=metrics['repairability_score'],
                life_extension_years=metrics['life_extension_years'],
                waste_reduction_pct=metrics['waste_reduction_pct'],
                co2_offset_kg=metrics['co2_offset_kg']
            )
            db.session.add(pred_record)
            
            # 6. Save Recommendation Record
            rec_record = Recommendation(
                product_id=product_record.id,
                recommendation_type=analysis_result['predicted_class'],
                recommendation_details=json.dumps(analysis_result['recommendations'])
            )
            db.session.add(rec_record)
            
            db.session.commit()
            
            flash('Product successfully analyzed using SVM Machine Learning model!', 'success')
            return redirect(url_for('products.result', product_id=product_record.id))
            
        except Exception as e:
            db.session.rollback()
            flash(f'Inference or database error: {str(e)}', 'danger')
            return render_template(
                'analyze_product.html',
                form_data=request.form,
                categories=CATEGORIES,
                conditions=CONDITIONS,
                damage_levels=DAMAGE_LEVELS,
                functional_statuses=FUNCTIONAL_STATUSES,
                repairabilities=REPAIRABILITIES,
                usage_frequencies=USAGE_FREQUENCIES
            )
            
    return render_template(
        'analyze_product.html',
        form_data={},
        categories=CATEGORIES,
        conditions=CONDITIONS,
        damage_levels=DAMAGE_LEVELS,
        functional_statuses=FUNCTIONAL_STATUSES,
        repairabilities=REPAIRABILITIES,
        usage_frequencies=USAGE_FREQUENCIES
    )


@products_bp.route('/result/<int:product_id>')
@login_required
def result(product_id):
    product = db.get_or_404(Product, product_id)
    user = db.session.get(User, session['user_id'])
    
    # Ownership verification
    if product.user_id != user.id and not user.is_admin():
        flash('Unauthorized access to product analysis result.', 'danger')
        return redirect(url_for('user.dashboard'))
        
    prediction = Prediction.query.filter_by(product_id=product.id).first()
    rec_record = Recommendation.query.filter_by(product_id=product.id).first()
    
    recommendations_data = json.loads(rec_record.recommendation_details) if rec_record else {}
    
    # Category icon mapping
    category_icons = {
        'Electronics': 'bi-cpu',
        'Mobile Phones': 'bi-phone',
        'Laptops': 'bi-laptop',
        'Home Appliances': 'bi-plug',
        'Furniture': 'bi-lamp',
        'Clothing': 'bi-handbag',
        'Accessories': 'bi-watch',
        'Other': 'bi-box-seam'
    }
    
    # Class theme color mapping
    class_badges = {
        'Resalable': 'bg-success',
        'Reusable': 'bg-primary',
        'Repairable': 'bg-warning text-dark',
        'Recyclable': 'bg-info text-dark'
    }
    
    return render_template(
        'analysis_result.html',
        product=product,
        prediction=prediction,
        recommendations=recommendations_data,
        category_icon=category_icons.get(product.category, 'bi-box-seam'),
        class_badge=class_badges.get(prediction.predicted_class, 'bg-success')
    )


@products_bp.route('/my-products')
@login_required
def my_products():
    user_id = session['user_id']
    category_filter = request.args.get('category', '').strip()
    status_filter = request.args.get('status', '').strip()
    search_query = request.args.get('q', '').strip()
    
    query = Product.query.filter_by(user_id=user_id)
    
    if category_filter:
        query = query.filter(Product.category == category_filter)
    if search_query:
        query = query.filter(Product.product_name.ilike(f'%{search_query}%'))
        
    products_list = query.order_by(Product.created_at.desc()).all()
    
    # Filter by prediction status if requested
    if status_filter:
        products_list = [p for p in products_list if p.prediction and p.prediction.predicted_class == status_filter]
        
    return render_template(
        'my_products.html',
        products=products_list,
        categories=CATEGORIES,
        selected_category=category_filter,
        selected_status=status_filter,
        search_query=search_query
    )


@products_bp.route('/view/<int:product_id>')
@login_required
def view_product(product_id):
    product = db.get_or_404(Product, product_id)
    user = db.session.get(User, session['user_id'])
    
    if product.user_id != user.id and not user.is_admin():
        flash('Unauthorized access.', 'danger')
        return redirect(url_for('user.dashboard'))
        
    return redirect(url_for('products.result', product_id=product.id))


@products_bp.route('/delete/<int:product_id>', methods=['POST'])
@login_required
def delete_product(product_id):
    product = db.get_or_404(Product, product_id)
    user = db.session.get(User, session['user_id'])
    
    if product.user_id != user.id and not user.is_admin():
        flash('Unauthorized deletion attempt.', 'danger')
        return redirect(url_for('user.dashboard'))
        
    try:
        db.session.delete(product)
        db.session.commit()
        flash('Product analysis record successfully deleted.', 'info')
    except Exception as e:
        db.session.rollback()
        flash(f'Failed to delete record: {str(e)}', 'danger')
        
    # Redirect back to caller
    next_page = request.referrer or url_for('products.my_products')
    return redirect(next_page)
