from flask import Blueprint, render_template
from flask_login import login_required, current_user
from app.models.appointment import Appointment

dashboard_bp = Blueprint("dashboard", __name__)


# 🧠 Main dashboard (role-based)
@dashboard_bp.route("/dashboard")
@login_required
def dashboard():

    role = current_user.role

    if role == "admin":
        return render_template("dashboards/admin.html")

    elif role == "doctor":
        return render_template("dashboards/doctor.html")

    elif role == "nurse":
        return render_template("dashboards/nurse.html")

    elif role == "lab":
        return render_template("dashboards/lab.html")

    elif role == "pharmacy":
        return render_template("dashboards/pharmacy.html")

    return "Unknown role"


# 👨‍⚕️ Doctor Dashboard (with stats + appointments)
@dashboard_bp.route("/doctor/dashboard")
@login_required
def doctor_dashboard():

    appointments = Appointment.query.filter_by(
        doctor_id=current_user.id
    ).all()

    total = len(appointments)
    scheduled = len([a for a in appointments if a.status == "scheduled"])
    completed = len([a for a in appointments if a.status == "completed"])
    patients_count = len(set([a.patient_id for a in appointments]))

    return render_template(
        "dashboards/doctor.html",
        appointments=appointments,
        total=total,
        scheduled=scheduled,
        completed=completed,
        patients_count=patients_count
    )
