import sqlite3
from werkzeug.security import generate_password_hash
from pathlib import Path
BASE_DIR=Path(__file__).resolve().parent
# connect to database
conn = sqlite3.connect(BASE_DIR/"hospital.db")
cursor = conn.cursor()
# execute sql file
with open(BASE_DIR/"database.sql","r") as file:
    cursor.executescript(file.read())
#insert sample records only on first setup
cursor.execute("SELECT COUNT(*) FROM users")

if cursor.fetchone()[0]==0:
    #insert sample patients
    cursor.executemany("""
        INSERT INTO patients
        (name, age, gender, phone, address)
        VALUES (?,?,?,?,?)
        """,
        [
            ("Ali Ahmed",25,"Male","03005789102","Islamabad"),
            ("Sara Khan",30,"Female","03012345678","Rawalpindi"),
            ("Ahmed Hassan",45,"Male","03056789199","Islamabad")
    ])
    #insert sample doctors
    cursor.executemany("""
        INSERT INTO doctors
        (name,specialization,email,phone)
        VALUES(?,?,?,?)
        """,
        [
            ("Dr. Hamza","Cardiology","hamza@gmail.com","03045678901"),
            ("Dr. Ayesha","General Medicine","ayesha@gmail.com","03045678123"),
            ("Dr. Usmann","Neurology","usman@gmail.com","03045678345")
    ])
    # Insert sample appointments
    cursor.executemany("""
        INSERT INTO appointments
        (patient_id, doctor_id, appointment_date, status)
        VALUES (?, ?, ?, ?)
    """, [
        (1, 1, "2026-12-28", "Scheduled"),
        (2, 2, "2026-12-29", "Scheduled"),
        (3, 3, "2026-12-30", "Scheduled")
    ])
    # Create admin account with hashed password
    cursor.execute("""
        INSERT INTO users (username, password_hash)
        VALUES (?, ?)
    """, ("admin", generate_password_hash("Hospital@123")))

    print("Sample records inserted successfully!")

else:
    print("Database already initialized.")

# Save changes and close connection
conn.commit()
conn.close()

print("Hospital database created successfully!")
