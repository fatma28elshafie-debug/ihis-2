from app import db
from datetime import datetime

class MedicalRecord(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    patient_id = db.Column(db.Integer, db.ForeignKey("patient.id"))
    doctor_id = db.Column(db.Integer, db.ForeignKey("user.id"))

    diagnosis = db.Column(db.Text, nullable=False)
    prescription = db.Column(db.Text)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)
