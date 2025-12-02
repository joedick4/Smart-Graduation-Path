from flask import render_template, request, jsonify, redirect, url_for
from . import bp
from ..models import Student, Recommendation
from ..extensions import db
from flask_login import login_required, current_user
from ..recommendation.ml_engine import RecommendationEngine

@bp.route('/dashboard')
@login_required
def dashboard():
    student = Student.query.filter_by(user_id=current_user.user_id).first()
    return render_template('student_dashboard.html', student=student)

@bp.route('/generate', methods=['POST'])
@login_required
def generate_recommendation():
    student = Student.query.filter_by(user_id=current_user.user_id).first()
    engine = RecommendationEngine()
    rec = engine.recommend_for_student(student)
    db_rec = Recommendation(
        student_id=student.student_id,
        recommended_semester=rec.get('semester'),
        recommended_courses=rec.get('courses'),
        predicted_graduation_date=rec.get('predicted_graduation_date'),
        risk_level=rec.get('risk'),
        explanation=rec.get('explanation')
    )
    db.session.add(db_rec)
    db.session.commit()
    return render_template('recommend_results.html', rec=rec)
