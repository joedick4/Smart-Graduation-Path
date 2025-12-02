from flask import render_template, request, redirect, url_for, flash, current_app
from werkzeug.security import generate_password_hash, check_password_hash
from . import bp
from ..extensions import db
from ..models import User, Student
from flask_login import login_user, logout_user, login_required

@bp.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        user = User.query.filter_by(email=email).first()
        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            return redirect(url_for('students.dashboard'))
        flash('Invalid credentials', 'danger')
    return render_template('login.html')

@bp.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('auth.login'))

@bp.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        data = request.form
        hashed = generate_password_hash(data['password'])
        user = User(email=data['email'], password_hash=hashed, role='student')
        db.session.add(user)
        db.session.commit()
        student = Student(user_id=user.user_id, matric_no=data.get('matric_no','TEMP'), first_name=data['first_name'], last_name=data['last_name'])
        db.session.add(student)
        db.session.commit()
        flash('Account created. Please login.', 'success')
        return redirect(url_for('auth.login'))
    return render_template('register.html')
