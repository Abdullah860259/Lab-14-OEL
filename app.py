
import sqlite3
import secrets
from pathlib import Path
from functools import wraps

from flask import (
    Flask, render_template, request,
    redirect, url_for, session, flash
)

from flask_wtf.csrf import CSRFProtect
from werkzeug.security import check_password_hash


# Application configuration

app = Flask(__name__)

app.config["SECRET_KEY"] = secrets.token_hex(32)
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

csrf = CSRFProtect(app)

BASE_DIR = Path(__file__).resolve().parent


# Database connection

def connect_db():
    conn = sqlite3.connect(BASE_DIR / "hospital.db")
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


# Protect pages from unauthorized access

def login_required(function):

    @wraps(function)
    def wrapper(*args, **kwargs):

        if "user_id" not in session:
            flash("Please sign in to continue.", "error")
            return redirect(url_for("login"))

        return function(*args, **kwargs)

    return wrapper


# Server-side input validation

def validate_patient(form):

    name = form.get("name", "").strip()
    age = form.get("age", "").strip()
    gender = form.get("gender", "").strip()
    phone = form.get("phone", "").strip()
    address = form.get("address", "").strip()

    if not name or len(name) > 100:
        return None, "Please enter a valid patient name."

    if not age.isascii() or not age.isdigit():
        return None, "Age must be a valid number."

    if len(age) > 3 or not 0 <= int(age) <= 120:
        return None, "Age must be between 0 and 120."

    if gender not in ["Male", "Female", "Other"]:
        return None, "Please select a valid gender."

    if not phone.isascii() or not phone.isdigit():
        return None, "Phone number must contain digits only."

    if len(phone) != 11:
        return None, "Phone number must contain 11 digits."

    if len(address) > 250:
        return None, "Address is too long."

    return (name, int(age), gender, phone, address), None


# Login page

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if not username or not password:
            flash("Please enter your login details.", "error")
            return render_template("login.html")

        if len(username) > 50 or len(password) > 128:
            flash("Invalid login credentials.", "error")
            return render_template("login.html")

        conn = connect_db()

        user = conn.execute("""
            SELECT user_id, username, password_hash
            FROM users
            WHERE username = ?
        """, (username,)).fetchone()

        conn.close()

        if user and check_password_hash(user[2], password):

            session.clear()
            session["user_id"] = user[0]
            session["username"] = user[1]

            flash("Welcome back to PixelCare! ♡", "success")

            return redirect(url_for("dashboard"))

        else:
            flash("Invalid username or password.", "error")

    return render_template("login.html")


# Logout

@app.route("/logout", methods=["POST"])
@login_required
def logout():

    session.clear()

    flash("You have been logged out safely.", "success")

    return redirect(url_for("login"))


# Dashboard

@app.route("/")
@login_required
def dashboard():

    conn = connect_db()

    patient_count = conn.execute(
        "SELECT COUNT(*) FROM patients"
    ).fetchone()[0]

    doctor_count = conn.execute(
        "SELECT COUNT(*) FROM doctors"
    ).fetchone()[0]

    appointment_count = conn.execute(
        "SELECT COUNT(*) FROM appointments"
    ).fetchone()[0]

    patients = conn.execute("""
        SELECT * FROM patients
        ORDER BY patient_id DESC
        LIMIT 5
    """).fetchall()

    conn.close()

    return render_template(
        "dashboard.html",
        patient_count=patient_count,
        doctor_count=doctor_count,
        appointment_count=appointment_count,
        patients=patients
    )


# View and search patients

@app.route("/patients")
@login_required
def patients():

    search = request.args.get("search", "").strip()

    conn = connect_db()

    if search:

        records = conn.execute("""
            SELECT * FROM patients
            WHERE patient_id = ? OR name LIKE ?
            ORDER BY patient_id
        """, (search, "%" + search + "%")).fetchall()

    else:

        records = conn.execute("""
            SELECT * FROM patients
            ORDER BY patient_id
        """).fetchall()

    conn.close()

    return render_template(
        "patients.html",
        patients=records,
        search=search
    )


# Register new patient

@app.route("/register", methods=["GET", "POST"])
@login_required
def register():

    if request.method == "POST":

        data, error = validate_patient(request.form)

        if error:
            flash(error, "error")
            return render_template("register.html")

        conn = connect_db()

        conn.execute("""
            INSERT INTO patients
            (name, age, gender, phone, address)
            VALUES (?, ?, ?, ?, ?)
        """, data)

        conn.commit()
        conn.close()

        flash("Patient registered successfully!", "success")

        return redirect(url_for("patients"))

    return render_template("register.html")


# Update patient information

@app.route("/edit/<int:patient_id>", methods=["GET", "POST"])
@login_required
def edit(patient_id):

    conn = connect_db()

    patient = conn.execute("""
        SELECT * FROM patients
        WHERE patient_id = ?
    """, (patient_id,)).fetchone()

    if patient is None:

        conn.close()

        flash("Patient record not found.", "error")

        return redirect(url_for("patients"))

    if request.method == "POST":

        data, error = validate_patient(request.form)

        if error:

            conn.close()
            flash(error, "error")

            return render_template(
                "edit.html",
                patient=patient
            )

        conn.execute("""
            UPDATE patients
            SET name = ?, age = ?, gender = ?,
                phone = ?, address = ?
            WHERE patient_id = ?
        """, (*data, patient_id))

        conn.commit()
        conn.close()

        flash("Patient information updated successfully!", "success")

        return redirect(url_for("patients"))

    conn.close()

    return render_template(
        "edit.html",
        patient=patient
    )


# Delete patient

@app.route("/delete/<int:patient_id>", methods=["POST"])
@login_required
def delete(patient_id):

    conn = connect_db()

    try:

        result = conn.execute("""
            DELETE FROM patients
            WHERE patient_id = ?
        """, (patient_id,))

        conn.commit()

        if result.rowcount == 0:
            flash("Patient record not found.", "error")

        else:
            flash("Patient record deleted successfully.", "success")

    except sqlite3.IntegrityError:

        conn.rollback()

        flash(
            "Cannot delete a patient with existing appointments.",
            "error"
        )

    finally:
        conn.close()

    return redirect(url_for("patients"))


# Doctors page

@app.route("/doctors")
@login_required
def doctors():

    conn = connect_db()

    records = conn.execute("""
        SELECT * FROM doctors
        ORDER BY doctor_id
    """).fetchall()

    conn.close()

    return render_template(
        "doctors.html",
        doctors=records
    )


# Appointments page

@app.route("/appointments")
@login_required
def appointments():

    conn = connect_db()

    records = conn.execute("""
        SELECT appointments.appointment_id,
               patients.name,
               doctors.name,
               doctors.specialization,
               appointments.appointment_date,
               appointments.status

        FROM appointments

        JOIN patients
            ON appointments.patient_id = patients.patient_id

        JOIN doctors
            ON appointments.doctor_id = doctors.doctor_id

        ORDER BY appointments.appointment_date
    """).fetchall()

    conn.close()

    return render_template(
        "appointments.html",
        appointments=records
    )


# Run Flask application

if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
