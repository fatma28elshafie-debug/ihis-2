from flask import Blueprint, render_template, request
from flask_login import login_required, current_user

from app.models.patient import Patient
from app.models.medical_record import MedicalRecord
from app.models.user import User
from app.services.medical_service import create_medical_record

patient_bp = Blueprint("patient", __name__)


# 📋 List Patients
@patient_bp.route("/patients")
@login_required
def list_patients():
    patients = Patient.query.all()
    return render_template("patients.html", patients=patients)


# 💉 Add Medical Record
@patient_bp.route("/patients/<int:patient_id>/add_record", methods=["POST"])
@login_required
def add_record(patient_id):

    diagnosis = request.form.get("diagnosis")
    prescription = request.form.get("prescription")

    record = create_medical_record(
        patient_id=patient_id,
        doctor_id=current_user.id,
        diagnosis=diagnosis,
        prescription=prescription,
        appointment_id=request.form.get("appointment_id")
    )

    return f"Medical record created with id {record.id}"


# 🧾 Patient History
@patient_bp.route("/patients/<int:patient_id>/history")
@login_required
def patient_history(patient_id):

    patient = Patient.query.get_or_404(patient_id)

    records = MedicalRecord.query.filter_by(patient_id=patient_id).all()

    # 👇 نضيف اسم الدكتور لكل record
    for r in records:
        doctor = User.query.get(r.doctor_id)
        r.doctor_name = doctor.username if doctor else "Unknown"

    return render_template(
        "patients/history.html",
        patient=patient,
        records=records
    )
