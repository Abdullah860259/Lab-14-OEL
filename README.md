# PixelCare Hospital Management System

**Web interface:** [https://pixelcare.pythonanywhere.com/](https://pixelcare.pythonanywhere.com/)

CS-117: Application of ICT

Lab 14 OEL | BESE-17 A | 1/1/2027

Submitted by Shaheer Ahmad Mirza (586378), Abdullah Anwar (588618), Hania Nauman (591944) and Rameen Arjmand (584654).

Submitted to Saud Kamran. School of Electrical Engineering and Computer Science (SEECS), National University of Sciences & Technology (NUST).

PixelCare is a Flask and SQLite hospital administration portal. It brings patient records, the doctor directory and appointment information into one browser-based workspace.

## Implemented features

- **Sign-in and sign-out** — Password hashes and Flask sessions protect the web workspace. Forms use CSRF protection.
- **Dashboard** — Shows patient, doctor and appointment totals, the five most recently registered patients and shortcuts to key pages.
- **Patient records** — Register, search by name or ID, edit and delete patients. Forms validate names, age (0–120), gender and 11-digit phone numbers. Patients with existing appointments cannot be deleted.
- **Doctor directory** — View doctors, their specializations and contact details.
- **Appointment directory** — View visits by date with the patient, assigned doctor, specialization and status. The page summarizes scheduled, completed and cancelled records.
- **Interface** — Responsive layouts, pixel-art illustrations and feedback messages support navigation and data entry.

Doctor and appointment pages are read-only in the web interface. The repository also includes a separate command-line menu for adding, viewing, searching, updating and deleting patients.

## Working:

PixelCare uses Flask to handle browser requests and render HTML templates. The application reads and writes records in a local SQLite database named hospital.db. The templates display the results, while the shared layout provides navigation between the dashboard, patient records, doctors and appointments. CSS and SVG assets provide the responsive layout and pixel-art styling.

After a successful sign-in, Flask stores the user ID and username in the session. Protected routes check for a signed-in user before showing workspace pages. Signing out clears the session and returns the user to the login page. The application uses password hashes for verification and CSRF tokens on forms that submit changes.

## Working with patient records

From the dashboard, an administrator can open the registration form or go to the patient directory. Registration collects a name, age, gender, phone number and optional address. After a successful submission, the application saves the record and redirects to the directory.

The directory can search by patient ID or a partial name. Each record can be opened for editing or deleted after a confirmation prompt. The server validates the submitted values before saving. Names must be present and no longer than 100 characters, age must be between 0 and 120, gender must be Male, Female or Other, and the phone number must contain exactly 11 digits. Addresses are limited to 250 characters.

SQLite foreign keys protect appointment relationships. If a patient has an existing appointment, the application prevents deletion and displays an error. This keeps the appointment linked to its patient.

## Doctors, appointments and stored data

The doctor directory displays each doctor's name, specialization, email and phone number. The appointment directory combines appointment records with patient and doctor information, then orders the results by appointment date. It displays the assigned doctor, specialization and status alongside each visit.

The database contains four main tables. Patients and doctors each have a unique ID. Appointments reference both IDs and store a date and status, which defaults to Scheduled. The users table stores unique usernames and password hashes for sign-in. The appointment page counts scheduled, completed and cancelled records when those statuses are present.

The web pages currently provide viewing access to doctors and appointments. The separate command-line menu supports patient management, while the database verification script lists records and checks foreign-key relationships.

## Project structure

- `app.py` — Flask routes, authentication and patient validation
- `templates/` and `static/` — HTML pages, styles and illustrations
- `database.sql` and `hospital.db` — SQLite schema and database
- `init_db.py` — Database initialization and sample data
- `main.py` and `verify_db.py` — Command-line patient menu and database checks

## Contributors
- Shaheer Ahmad Mirza (586378)
- Abdullah Anwar (588618)
- Rameen Arjmand (584654)
- Hania Nauman (591944)