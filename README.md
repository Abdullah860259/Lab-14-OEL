**CS-117: Application of ICT**

**Lab 14 OEL**


# PixelCare Hospital Management System

**Web interface:** [https://pixelcare.pythonanywhere.com/](https://pixelcare.pythonanywhere.com/)

PixelCare is a hospital administration system with a menu-driven Python program and a Flask web interface. Both use SQLite to store patient records. The web interface also displays doctors and appointments.

## Implemented features

| Feature | Description |
| --- | --- |
| Sign-in and sign-out | Password hashes and Flask sessions protect the web workspace. Forms use CSRF protection. |
| Dashboard | Shows patient, doctor and appointment totals, the five most recently registered patients and shortcuts to key pages. |
| Patient records | Register, search by name or ID, edit and delete patients. Forms validate names, age (0–120), gender and 11-digit phone numbers. Patients with existing appointments cannot be deleted. |
| Doctor directory | View doctors, their specializations and contact details. |
| Appointment directory | View visits by date with the patient, assigned doctor, specialization and status. The page summarizes scheduled, completed and cancelled records. |
| Interface | Responsive layouts, pixel-art illustrations and feedback messages support navigation and data entry. |

The web workspace supports sign-in, patient registration and management, and viewing doctors and appointments. Doctor and appointment pages are read-only. The local command-line menu supports adding, viewing, searching, updating and deleting patients.

## How the system works

Flask handles browser requests and renders HTML templates. The application reads and writes hospital.db. The shared layout links to the dashboard, patient records, doctors and appointments. CSS and SVG assets provide responsive layouts and pixel-art illustrations.

After a successful sign-in, Flask stores the user ID and username in the session. Protected routes check for a signed-in user. Signing out clears the session and returns to the login page.

## Working with patient records

From the dashboard, an administrator can open the registration form or go to the patient directory. Registration collects a name, age, gender, phone number and optional address. After a successful submission, the application saves the record and redirects to the directory.

The directory searches by patient ID or partial name. Each record can be edited. Deletion requires confirmation. The server requires a nonempty name of at most 100 characters, an age from 0 to 120, a gender of Male, Female or Other, and exactly 11 ASCII digits for the phone number. The optional address is limited to 250 characters.

SQLite foreign keys protect appointment relationships. If a patient has an existing appointment, the application prevents deletion and displays an error. This keeps the appointment linked to its patient.

## Doctors, appointments and stored data

The doctor directory displays each doctor's name, specialization, email and phone number. The appointment directory combines appointment records with patient and doctor information, then orders the results by appointment date. It displays the assigned doctor, specialization and status alongside each visit. The appointment page counts scheduled, completed and cancelled records.

The database has four tables. Patients and doctors each have a primary key. Appointments reference both IDs and store a date and status, which defaults to Scheduled. Users have unique usernames and stored password hashes. The schema uses NOT NULL, UNIQUE, AUTOINCREMENT and an age check where appropriate.

## Security risks and measures

Hashed Passwords: The login form verifies password hashes, and session checks protect workspace routes.

Session Tokens: Flask-WTF checks CSRF tokens on POST requests, including login, logout and patient changes to prevent unauthorized changes.

SQL Injection: Parameterized SQL queries keep user values separate from SQL commands and prevents SQL injection.

SSL Certificate: The website uses a valid SSL certificate issued by Let's Encrypt.

Server-side validation: Server-side validation rejects invalid patient fields.

## Project files

| File or folder | Purpose |
| --- | --- |
| app.py | Flask routes, authentication and patient validation |
| templates/ and static/ | HTML pages, styles and illustrations |
| database.sql and hospital.db | SQLite schema and database |
| init_db.py | Database initialization and sample data |
| main.py and verify_db.py | Command-line patient menu and database checks |
| screenshots/ | Execution, database, interface and deployment evidence |

## Contributors

- Shaheer Ahmad Mirza (586378)
- Abdullah Anwar (588618)
- Rameen Arjmand (584654)
