from .extensions import db
from flask_login import UserMixin
from datetime import datetime
from sqlalchemy.dialects.mysql import JSON

class User(UserMixin, db.Model):
    __tablename__ = 'users'
    user_id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.Enum('student','adviser','admin'), nullable=False)
    status = db.Column(db.Enum('active','disabled'), default='active')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def get_id(self):
        return str(self.user_id)

class Program(db.Model):
    __tablename__ = 'programs'
    program_id = db.Column(db.Integer, primary_key=True)
    program_name = db.Column(db.String(150), nullable=False)
    department = db.Column(db.String(150), nullable=False)
    duration_years = db.Column(db.Integer, default=4)
    min_units_for_graduation = db.Column(db.Integer, default=120)

class Student(db.Model):
    __tablename__ = 'students'
    student_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id', ondelete='CASCADE'), unique=True)
    matric_no = db.Column(db.String(50), unique=True, nullable=False)
    first_name = db.Column(db.String(100), nullable=False)
    last_name = db.Column(db.String(100), nullable=False)
    gender = db.Column(db.Enum('male','female','other'))
    program_id = db.Column(db.Integer, db.ForeignKey('programs.program_id'))
    admission_year = db.Column(db.Integer)
    expected_graduation_year = db.Column(db.Integer)
    career_interest = db.Column(db.Text)
    current_cgpa = db.Column(db.Numeric(3,2))

    user = db.relationship('User', backref='student', uselist=False)
    program = db.relationship('Program', backref='students')

class Course(db.Model):
    __tablename__ = 'courses'
    course_id = db.Column(db.Integer, primary_key=True)
    course_code = db.Column(db.String(20), unique=True, nullable=False)
    course_title = db.Column(db.String(200), nullable=False)
    course_unit = db.Column(db.Integer, nullable=False)
    course_level = db.Column(db.Integer, nullable=False)
    semester = db.Column(db.Enum('first','second'), nullable=False)
    difficulty_level = db.Column(db.Integer, default=3)
    program_id = db.Column(db.Integer, db.ForeignKey('programs.program_id'))

class Prerequisite(db.Model):
    __tablename__ = 'prerequisites'
    prereq_id = db.Column(db.Integer, primary_key=True)
    course_id = db.Column(db.Integer, db.ForeignKey('courses.course_id', ondelete='CASCADE'))
    prereq_course_id = db.Column(db.Integer, db.ForeignKey('courses.course_id', ondelete='CASCADE'))

class StudentCourse(db.Model):
    __tablename__ = 'student_courses'
    record_id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.student_id', ondelete='CASCADE'))
    course_id = db.Column(db.Integer, db.ForeignKey('courses.course_id', ondelete='CASCADE'))
    session = db.Column(db.String(20))
    semester = db.Column(db.Enum('first','second'))
    grade = db.Column(db.String(2))
    status = db.Column(db.Enum('completed','enrolled','failed'), default='enrolled')

class HistoricalRecord(db.Model):
    __tablename__ = 'historical_records'
    hist_id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.student_id', ondelete='CASCADE'))
    course_id = db.Column(db.Integer, db.ForeignKey('courses.course_id', ondelete='CASCADE'))
    grade = db.Column(db.String(2))
    final_cgpa = db.Column(db.Numeric(3,2))
    time_to_graduation = db.Column(db.Integer)

class Recommendation(db.Model):
    __tablename__ = 'recommendations'
    rec_id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.student_id', ondelete='CASCADE'))
    generated_at = db.Column(db.DateTime, default=datetime.utcnow)
    recommended_semester = db.Column(db.String(20))
    recommended_courses = db.Column(JSON)
    predicted_graduation_date = db.Column(db.Date)
    risk_level = db.Column(db.Enum('low','medium','high'), default='medium')
    explanation = db.Column(db.Text)

class AdviserNote(db.Model):
    __tablename__ = 'adviser_notes'
    note_id = db.Column(db.Integer, primary_key=True)
    adviser_id = db.Column(db.Integer)
    student_id = db.Column(db.Integer, db.ForeignKey('students.student_id', ondelete='CASCADE'))
    note_content = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
