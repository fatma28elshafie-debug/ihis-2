from app import db
from flask_login import UserMixin

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(20), default="doctor")

    # 👇 العلاقة (داخل الكلاس مش بره)
    patients = db.relationship("Patient", backref="doctor", lazy=True)
    medical_records = db.relationship("MedicalRecord", backref="doctor", lazy=True)
