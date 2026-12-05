# Cmpsc-463---Health-care-project
Smart Healthcare Appointment Scheduler


## Website and Flask integration

Run the website from the project root with `python app.py`, then open
`http://127.0.0.1:5000/`. The website pages now use the Flask API for doctor
search, appointment slot lookup, recommendations, booking, cancellation, and
the admin overview.

The current demo stores appointments in one shared database. It does not have
patient login or separate patient accounts, so the My Appointments page shows
all bookings in the demo database. Email, phone number, and reason for visit
are collected by the form but are not stored because the current SQLite schema
only stores the patient's name and selected slot.
