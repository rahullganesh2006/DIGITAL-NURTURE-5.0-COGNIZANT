from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Department(db.Model):
    __tablename__ = "departments"

    department_id = db.Column(db.Integer, primary_key=True)
    department_name = db.Column(db.String(100))
    head_of_dept = db.Column(db.String(100))
    budget = db.Column(db.Float)


class Student(db.Model):
    __tablename__ = "students"

    student_id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(50))
    last_name = db.Column(db.String(50))
    email = db.Column(db.String(100))
    date_of_birth = db.Column(db.Date)
    enrollment_year = db.Column(db.Integer)

    department_id = db.Column(
        db.Integer,
        db.ForeignKey("departments.department_id")
    )


class Course(db.Model):
    __tablename__ = "courses"

    course_id = db.Column(db.Integer, primary_key=True)
    course_name = db.Column(db.String(150))
    course_code = db.Column(db.String(20))
    credits = db.Column(db.Integer)
    duration_months = db.Column(db.Integer)

    department_id = db.Column(
        db.Integer,
        db.ForeignKey("departments.department_id")
    )


class Enrollment(db.Model):
    __tablename__ = "enrollments"

    enrollment_id = db.Column(db.Integer, primary_key=True)

    student_id = db.Column(
        db.Integer,
        db.ForeignKey("students.student_id")
    )

    course_id = db.Column(
        db.Integer,
        db.ForeignKey("courses.course_id")
    )

    enrollment_date = db.Column(db.Date)

    grade = db.Column(db.String(2))