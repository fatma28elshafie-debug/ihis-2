from app import db
from app.models.medical_record import MedicalRecord
from app.models.appointment import Appointment

def create_medical_record(patient_id, doctor_id, diagnosis, prescription, appointment_id=None):

    record = MedicalRecord(
        patient_id=patient_id,
        doctor_id=doctor_id,
        diagnosis=diagnosis,
        prescription=prescription
    )

    db.session.add(record)

    # 👇 لو فيه appointment
    if appointment_id:
        appointment = Appointment.query.get(appointment_id)
        if appointment:
            appointment.status = "completed"

    db.session.commit()

    return record
