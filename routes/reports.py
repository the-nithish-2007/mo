"""
Intelligent Product Life-Cycle Analysis and Sustainable Recommendation System
PDF Report Generation and Download Route using ReportLab
"""
import os
import json
from datetime import datetime, timezone
from flask import Blueprint, send_file, flash, redirect, url_for, session, abort
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, KeepTogether

from config import Config
from database import db, Product, Prediction, Recommendation, Report, User

reports_bp = Blueprint('reports', __name__, url_prefix='/reports')

def generate_pdf_report(product, prediction, recommendations_dict, user):
    """
    Constructs a professional, publication-quality sustainability assessment report in PDF format.
    """
    os.makedirs(Config.REPORTS_FOLDER, exist_ok=True)
    report_filename = f"lifecycle_report_prod_{product.id}_{int(datetime.now(timezone.utc).timestamp())}.pdf"
    pdf_path = os.path.join(Config.REPORTS_FOLDER, report_filename)
    
    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=letter,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )
    
    styles = getSampleStyleSheet()
    primary_color = colors.HexColor('#0F5132')  # Forest dark green
    accent_color = colors.HexColor('#198754')   # Emerald green
    navy_color = colors.HexColor('#0d1b2a')     # Dark navy
    light_bg = colors.HexColor('#F8F9FA')       # Light gray background
    
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=18,
        leading=22,
        textColor=navy_color,
        alignment=1
    )
    
    subtitle_style = ParagraphStyle(
        'DocSubTitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=14,
        textColor=colors.HexColor('#495057'),
        alignment=1
    )
    
    section_heading = ParagraphStyle(
        'SectionHeading',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=16,
        textColor=primary_color,
        spaceBefore=10,
        spaceAfter=6
    )
    
    body_style = ParagraphStyle(
        'ReportBody',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=13,
        textColor=colors.HexColor('#212529')
    )
    
    bold_body = ParagraphStyle(
        'BoldBody',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9,
        leading=13,
        textColor=navy_color
    )

    story = []
    
    # 1. Header Banner
    story.append(Paragraph("INTELLIGENT PRODUCT LIFE-CYCLE ANALYSIS", title_style))
    story.append(Paragraph("AI-Driven Sustainable Assessment & Circular Recommendation Report | SVM Engine", subtitle_style))
    story.append(Spacer(1, 10))
    story.append(HRFlowable(width="100%", thickness=2, color=accent_color, spaceBefore=4, spaceAfter=12))
    
    # Metadata Row
    meta_data = [
        [
            Paragraph(f"<b>Report ID:</b> #LCA-{product.id:05d}", body_style),
            Paragraph(f"<b>Generated For:</b> {user.name} ({user.email})", body_style),
            Paragraph(f"<b>Date:</b> {datetime.now(timezone.utc).strftime('%B %d, %Y')}", body_style)
        ]
    ]
    meta_table = Table(meta_data, colWidths=[160, 220, 150])
    meta_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#E9ECEF')),
        ('PADDING', (0,0), (-1,-1), 6),
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(meta_table)
    story.append(Spacer(1, 14))
    
    # 2. Product Profile
    story.append(Paragraph("1. PRODUCT SPECIFICATION & PHYSICAL ASSESSMENT", section_heading))
    product_table_data = [
        [Paragraph("<b>Product Name</b>", bold_body), Paragraph(product.product_name, body_style),
         Paragraph("<b>Category</b>", bold_body), Paragraph(product.category, body_style)],
        [Paragraph("<b>Product Age</b>", bold_body), Paragraph(f"{product.age} Years", body_style),
         Paragraph("<b>Condition</b>", bold_body), Paragraph(product.condition, body_style)],
        [Paragraph("<b>Damage Level</b>", bold_body), Paragraph(product.damage_level, body_style),
         Paragraph("<b>Functional Status</b>", bold_body), Paragraph(product.functional_status, body_style)],
        [Paragraph("<b>Repairability</b>", bold_body), Paragraph(product.repairability, body_style),
         Paragraph("<b>Usage Frequency</b>", bold_body), Paragraph(product.usage_frequency, body_style)],
        [Paragraph("<b>Original Price</b>", bold_body), Paragraph(f"${product.original_price:,.2f}", body_style),
         Paragraph("<b>Current Market Value</b>", bold_body), Paragraph(f"${product.market_value:,.2f}", body_style)],
    ]
    p_table = Table(product_table_data, colWidths=[120, 145, 130, 135])
    p_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), light_bg),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CED4DA')),
        ('PADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(p_table)
    story.append(Spacer(1, 14))
    
    # 3. SVM Classification & Decision Function
    story.append(Paragraph("2. SVM MACHINE LEARNING INFERENCE & DECISION BOUNDARIES", section_heading))
    svm_summary_data = [
        [
            Paragraph("<b>Predicted Lifecycle Strategy:</b>", bold_body),
            Paragraph(f"<font color='#0F5132' size='11'><b>{prediction.predicted_class.upper()}</b></font>", bold_body)
        ],
        [
            Paragraph("<b>Model Architecture:</b>", bold_body),
            Paragraph("Support Vector Classifier (SVC) with Radial Basis Function (RBF) Kernel", body_style)
        ],
        [
            Paragraph("<b>Calibrated Confidence:</b>", bold_body),
            Paragraph(f"<b>{prediction.calibrated_probability:.2f}%</b> (Platt Scaling via logistic sigmoid transformation)", body_style)
        ],
        [
            Paragraph("<b>Raw Decision Function Value:</b>", bold_body),
            Paragraph(f"<b>{prediction.decision_score:.4f}</b> (Hyperplane geometric margin distance)", body_style)
        ]
    ]
    svm_table = Table(svm_summary_data, colWidths=[180, 350])
    svm_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#D1E7DD')),
        ('BOX', (0,0), (-1,-1), 1, accent_color),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(svm_table)
    story.append(Spacer(1, 14))
    
    # 4. Sustainability & Environmental Metrics
    story.append(Paragraph("3. CIRCULAR ECONOMY & SUSTAINABILITY INDEX", section_heading))
    metrics_data = [
        [
            Paragraph("<b>Metric Indicator</b>", bold_body),
            Paragraph("<b>Score / Value</b>", bold_body),
            Paragraph("<b>Assessment Benchmark</b>", bold_body)
        ],
        [
            Paragraph("Overall Sustainability Score", body_style),
            Paragraph(f"<b>{prediction.sustainability_score:.1f} / 100</b>", bold_body),
            Paragraph("Weighted composite score across 6 lifecycle indicators", body_style)
        ],
        [
            Paragraph("Product Condition Score", body_style),
            Paragraph(f"{prediction.condition_score:.1f} / 100", body_style),
            Paragraph("Operational integrity factoring physical wear & tear", body_style)
        ],
        [
            Paragraph("Repairability Score", body_style),
            Paragraph(f"{prediction.repairability_score:.1f} / 100", body_style),
            Paragraph("Ease of sourcing parts and resolving defects", body_style)
        ],
        [
            Paragraph("Reusability Score", body_style),
            Paragraph(f"{prediction.reusability_score:.1f} / 100", body_style),
            Paragraph("Viability for secondary / repurposed utilization", body_style)
        ],
        [
            Paragraph("Estimated Life Extension", body_style),
            Paragraph(f"<b>+{prediction.life_extension_years:.1f} Years</b>", bold_body),
            Paragraph("Expected additional lifespan if recommendation followed", body_style)
        ],
        [
            Paragraph("Waste Reduction Potential", body_style),
            Paragraph(f"<b>{prediction.waste_reduction_pct:.1f}%</b>", bold_body),
            Paragraph("Mass percentage diverted from municipal landfill", body_style)
        ],
        [
            Paragraph("Avoided Carbon Footprint", body_style),
            Paragraph(f"<b>{prediction.co2_offset_kg:.1f} kg CO2e</b>", bold_body),
            Paragraph("Manufacturing greenhouse gas emissions prevented", body_style)
        ],
    ]
    m_table = Table(metrics_data, colWidths=[180, 110, 240])
    m_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), primary_color),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CED4DA')),
        ('PADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(m_table)
    story.append(Spacer(1, 14))
    
    # 5. Tailored Recommendations
    story.append(Paragraph("4. ACTIONABLE CIRCULAR RECOMMENDATIONS", section_heading))
    
    repair_info = recommendations_dict.get('repair', {})
    reuse_info = recommendations_dict.get('reuse', {})
    resale_info = recommendations_dict.get('resale', {})
    recycle_info = recommendations_dict.get('recycling', {})
    
    rec_text = [
        f"<b>PRIMARY STRATEGY: {prediction.predicted_class.upper()}</b><br/>{recommendations_dict.get('summary', '')}<br/><br/>",
        f"<b>A. Repair Protocol:</b> {repair_info.get('repair_viability', '')} | Estimated Cost: {repair_info.get('estimated_repair_cost', 'N/A')}<br/>",
        f"Maintenance Suggestion: {repair_info.get('maintenance_suggestion', '')}<br/><br/>",
        f"<b>B. Repurposing & Creative Reuse:</b> {reuse_info.get('practical_suggestions', '')}<br/><br/>",
        f"<b>C. Resale Valuation:</b> Fair Secondary Market Value: {resale_info.get('estimated_resale_range', 'N/A')}<br/><br/>",
        f"<b>D. End-of-Life Recycling:</b> {recycle_info.get('disposal_instructions', '')} "
        f"Target method: {recycle_info.get('recommended_method', '')}"
    ]
    
    rec_paragraph = Paragraph("".join(rec_text), body_style)
    rec_box = Table([[rec_paragraph]], colWidths=[530])
    rec_box.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), light_bg),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#CED4DA')),
        ('PADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(rec_box)
    story.append(Spacer(1, 20))
    
    # 6. Certification & Signoff
    footer_text = (
        "<i>This report was dynamically generated by the Intelligent Product Life-Cycle Analysis System "
        "using Support Vector Machine (SVM) classification and circular economy heuristic engines. "
        "Verified for academic capstone demonstration.</i>"
    )
    story.append(Paragraph(footer_text, subtitle_style))
    
    doc.build(story)
    return pdf_path


@reports_bp.route('/download/<int:product_id>')
def download_report(product_id):
    if 'user_id' not in session:
        flash('Please login to download reports.', 'warning')
        return redirect(url_for('auth.login'))
        
    user_id = session['user_id']
    user = db.session.get(User, user_id)
    product = db.get_or_404(Product, product_id)
    
    # Access control: only owner or admin can download
    if product.user_id != user_id and not user.is_admin():
        flash('You are not authorized to view this report.', 'danger')
        return redirect(url_for('user.dashboard'))
        
    prediction = Prediction.query.filter_by(product_id=product.id).first()
    if not prediction:
        flash('Prediction record not found for this product.', 'danger')
        return redirect(url_for('user.dashboard'))
        
    rec_record = Recommendation.query.filter_by(product_id=product.id).first()
    rec_dict = json.loads(rec_record.recommendation_details) if rec_record else {}
    
    # Generate fresh PDF
    pdf_path = generate_pdf_report(product, prediction, rec_dict, user)
    
    # Save report record in DB if not already saved
    existing_rep = Report.query.filter_by(product_id=product.id).first()
    if not existing_rep:
        new_rep = Report(
            user_id=product.user_id,
            product_id=product.id,
            report_path=pdf_path
        )
        db.session.add(new_rep)
        db.session.commit()
    else:
        existing_rep.report_path = pdf_path
        db.session.commit()
        
    return send_file(
        pdf_path,
        as_attachment=True,
        download_name=f"Sustainability_Report_{product.product_name.replace(' ', '_')}.pdf",
        mimetype='application/pdf'
    )
