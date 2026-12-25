
import sqlite3
from pathlib import Path

conn = sqlite3.connect(Path(__file__).resolve().parent / "hospital.db")
cursor = conn.cursor()

# Display all tables
print("\n===== DATABASE TABLES =====")
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
for row in cursor.fetchall():
    print(row[0])

# Display patient records
print("\n===== PATIENT RECORDS =====")
cursor.execute("SELECT * FROM patients")
for row in cursor.fetchall():
    print(row)

# Display doctor records
print("\n===== DOCTOR RECORDS =====")
cursor.execute("SELECT * FROM doctors")
for row in cursor.fetchall():
    print(row)

# Display appointments using JOIN
print("\n===== APPOINTMENT RECORDS =====")
cursor.execute("""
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
""")

for row in cursor.fetchall():
    print(row)

# Verify foreign key relationships
print("\n===== DATABASE INTEGRITY =====")
cursor.execute("PRAGMA foreign_key_check")
errors = cursor.fetchall()

if not errors:
    print("All foreign key relationships are valid.")
else:
    print("Foreign key errors:", errors)

conn.close()
