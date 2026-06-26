from app import db

class Patient(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer)
    disease = db.Column(db.String(200))

    doctor_id = db.Column(db.Integer, db.ForeignKey("user.id"))

    # 👇 هنا تحطيه (آخر الكلاس)
    medical_records = db.relationship("MedicalRecord", backref="patient", lazy=True)
