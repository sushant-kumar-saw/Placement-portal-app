from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime

db = SQLAlchemy()

# for user table
class User(UserMixin, db.Model):
    __tablename__ = "user"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(100), nullable=False)
    role = db.Column(db.String(20), nullable=False)
    is_approved = db.Column(db.Boolean, default=False)
    is_blacklisted = db.Column(db.Boolean, default=False)


# for student table
class Student(db.Model):
    __tablename__ = "student"

    sid = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    branch = db.Column(db.String(50), nullable=False)
    cgpa = db.Column(db.Float, nullable=False)
    resume = db.Column(db.String(200))

    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)

    user = db.relationship("User", backref="student", uselist=False)

    applications = db.relationship("Application", backref="student", cascade="all, delete")


# for company table
class Company(db.Model):
    __tablename__ = "company"

    cid = db.Column(db.Integer, primary_key=True)
    cname = db.Column(db.String(100), nullable=False)
    location = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(200))

    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)

    user = db.relationship("User", backref="company", uselist=False)

    drives = db.relationship("PlacementDrive", backref="company", cascade="all, delete")


# for placement table
class PlacementDrive(db.Model):
    __tablename__ = "placement_drive"

    did = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    salary = db.Column(db.Integer, nullable=False)
    eligibility_cgpa = db.Column(db.Float, nullable=False)

    is_approved = db.Column(db.Boolean, default=False)
    is_closed = db.Column(db.Boolean, default=False)

    company_id = db.Column(db.Integer, db.ForeignKey("company.cid"), nullable=False)

    applications = db.relationship("Application", backref="drive", cascade="all, delete")


# for application table
class Application(db.Model):
    __tablename__ = "application"

    aid = db.Column(db.Integer, primary_key=True)
    applied_date = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(50), default="Pending")

    student_id = db.Column(db.Integer, db.ForeignKey("student.sid"), nullable=False)
    drive_id = db.Column(db.Integer, db.ForeignKey("placement_drive.did"), nullable=False)

    __table_args__ = (
        db.UniqueConstraint("student_id", "drive_id", name="unique_application"),
    )