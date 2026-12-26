
import sqlite3
from pathlib import Path

# Database connection
def connect_db():
    conn = sqlite3.connect(
        Path(__file__).resolve().parent / "hospital.db"
    )
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


# Input validation
def patient_input():
    name = input("Enter patient name: ").strip()
    age = input("Enter age: ").strip()
    gender = input("Enter gender (Male/Female/Other): ").strip().title()
    phone = input("Enter phone number: ").strip()
    address = input("Enter address: ").strip()

    if not name or len(name) > 100:
        print("Name cannot be empty and must be 100 characters or fewer.")
        return None

    if not age.isascii() or not age.isdigit() or len(age) > 3:
        print("Invalid age.")
        return None

    if not 0 <= int(age) <= 120:
        print("Age must be between 0 and 120.")
        return None

    if gender not in ["Male", "Female", "Other"]:
        print("Gender must be Male, Female, or Other.")
        return None

    if not phone.isascii() or not phone.isdigit() or len(phone) != 11:
        print("Phone number must contain 11 digits.")
        return None

    if len(address) > 250:
        print("Address must be 250 characters or fewer.")
        return None

    return (name, int(age), gender, phone, address)


# Display records
def display_records(records):
    if not records:
        print("No records found.")
    else:
        for row in records:
            print("-" * 40)
            print("Patient ID:", row[0])
            print("Name:", row[1])
            print("Age:", row[2])
            print("Gender:", row[3])
            print("Phone:", row[4])
            print("Address:", row[5])


# 1. Add patient
def add_patient():
    print("\n===== ADD PATIENT =====")
    data = patient_input()

    if data is None:
        return

    conn = connect_db()

    conn.execute("""
        INSERT INTO patients
        (name, age, gender, phone, address)
        VALUES (?, ?, ?, ?, ?)
    """, data)

    conn.commit()
    conn.close()

    print("Patient added successfully!")


# 2. View all patients
def view_patients():
    print("\n===== ALL PATIENTS =====")

    conn = connect_db()
    records = conn.execute(
        "SELECT * FROM patients"
    ).fetchall()

    display_records(records)
    conn.close()


# 3. Search patient
def search_patient():
    print("\n===== SEARCH PATIENT =====")
    keyword = input("Enter patient name or ID: ").strip()

    conn = connect_db()

    records = conn.execute("""
        SELECT * FROM patients
        WHERE patient_id = ? OR name LIKE ?
    """, (keyword, "%" + keyword + "%")).fetchall()

    display_records(records)
    conn.close()


# 4. Update patient
def update_patient():
    print("\n===== UPDATE PATIENT =====")
    patient_id = input("Enter patient ID: ")

    conn = connect_db()

    record = conn.execute("""
        SELECT * FROM patients WHERE patient_id = ?
    """, (patient_id,)).fetchone()

    if record is None:
        print("Patient not found.")
        conn.close()
        return

    display_records([record])

    print("\nEnter updated information:")
    data = patient_input()

    if data is None:
        conn.close()
        return

    conn.execute("""
        UPDATE patients
        SET name = ?, age = ?, gender = ?,
            phone = ?, address = ?
        WHERE patient_id = ?
    """, (*data, patient_id))

    conn.commit()
    conn.close()

    print("Patient updated successfully!")


# 5. Delete patient
def delete_patient():
    print("\n===== DELETE PATIENT =====")
    patient_id = input("Enter patient ID: ")

    conn = connect_db()

    record = conn.execute("""
        SELECT * FROM patients WHERE patient_id = ?
    """, (patient_id,)).fetchone()

    if record is None:
        print("Patient not found.")
        conn.close()
        return

    display_records([record])
    confirm = input("Confirm deletion (yes/no): ")

    if confirm.lower() == "yes":
        try:
            conn.execute("""
                DELETE FROM patients
                WHERE patient_id = ?
            """, (patient_id,))

            conn.commit()
            print("Patient deleted successfully!")

        except sqlite3.IntegrityError:
            conn.rollback()
            print("Cannot delete patient with existing appointments.")
    else:
        print("Deletion cancelled.")

    conn.close()


# Main menu
def main():
    while True:
        print("\n================================")
        print("   HOSPITAL MANAGEMENT SYSTEM")
        print("================================")
        print("1. Add Patient")
        print("2. View All Patients")
        print("3. Search Patient")
        print("4. Update Patient")
        print("5. Delete Patient")
        print("6. Exit")
        print("================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_patient()

        elif choice == "2":
            view_patients()

        elif choice == "3":
            search_patient()

        elif choice == "4":
            update_patient()

        elif choice == "5":
            delete_patient()

        elif choice == "6":
            print("Thank you for using HMS!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()