from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///university.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.secret_key = 'yybbjj'

db = SQLAlchemy(app)


class Department(db.Model):
    __tablename__ = 'departments'

    department_id = db.Column(db.Integer, primary_key=True)
    department_name = db.Column(db.String(100), nullable=False, unique=True, index=True)


class Student(db.Model):
    __tablename__ = 'students'

    student_id = db.Column(db.Integer, primary_key=True)
    student_name = db.Column(db.String(100), nullable=False, index=True)
    major = db.Column(db.String(100), index=True)
    grade = db.Column(db.String(100), index=True)
    gpa = db.Column(db.Float, index=True)
    enrollments = db.relationship('Enrollment', backref='student', lazy=True)

    @property
    def id(self):
        return self.student_id


class Course(db.Model):
    __tablename__ = 'courses'

    course_id = db.Column(db.Integer, primary_key=True)
    course_name = db.Column(db.String(100), nullable=False, index=True)

    sections = db.relationship('Section', backref='course', lazy=True)


class Section(db.Model):
    __tablename__ = 'sections'

    section_id = db.Column(db.Integer, primary_key=True)

    course_id = db.Column(db.Integer,db.ForeignKey('courses.course_id'),index=True)

    time = db.Column(db.String(100))

    enrollments = db.relationship('Enrollment', backref='section', lazy=True)


class Enrollment(db.Model):
    __tablename__ = 'enrollments'

    enrollment_id = db.Column(db.Integer, primary_key=True)

    student_id = db.Column(db.Integer,db.ForeignKey('students.student_id'),nullable=False,index=True)

    section_id = db.Column(db.Integer,db.ForeignKey('sections.section_id'),nullable=False,index=True)


with app.app_context():
    db.create_all()