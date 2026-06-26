from app import db

class Appointment(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    patient_id = db.Column(db.Integer, db.ForeignKey("patient.id"))
    doctor_id = db.Column(db.Integer, db.ForeignKey("user.id"))

    date = db.Column(db.DateTime, nullable=False)
    status = db.Column(db.String(50), default="scheduled")
