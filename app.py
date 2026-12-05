
import os
from flask import Flask, jsonify, request, redirect

import healthcare_database as db
from main import find_best_appointments, load_table
from priority_queue import AppointmentPriorityQueue

# keep the database and website paths connected to this file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
db.DATABASE = os.path.join(BASE_DIR, "healthcare.db")

app = Flask(
    __name__,
    static_folder=os.path.join(BASE_DIR, "cmpsc463_FinalProj"),
    static_url_path=""
)


@app.route("/")
def home():
    return redirect("/pages/index.html")


# get all doctors from the database
@app.route("/api/doctors")
def get_doctors():
    doctors = load_table("doctors")

    return jsonify([
        {
            "doctor_id": doctor["doctor_id"],
            "name": doctor["name"],
            "specialty": doctor["specialty"]
        }
        for doctor in doctors
    ])


# get all available medical specialties
@app.route("/api/specialties")
def get_specialties():
    doctors = load_table("doctors")
    specialties = sorted({doctor["specialty"] for doctor in doctors})

    return jsonify(specialties)


# get available appointment slots for a doctor
@app.route("/api/doctors/<int:doctor_id>/slots")
def get_slots(doctor_id):
    conn = db.connect_db()

    cursor = conn.execute("""
        SELECT slot_id, appointment_date, start_time, end_time
        FROM appointment_slots
        WHERE doctor_id = ?
          AND status = 'Available'
          AND (
              appointment_date > date('now', 'localtime')
              OR (
                  appointment_date = date('now', 'localtime')
                  AND start_time > time('now', 'localtime')
              )
          )
        ORDER BY appointment_date, start_time
    """, (doctor_id,))

    slots = [
        {
            "slot_id": row[0],
            "appointment_date": row[1],
            "start_time": row[2],
            "end_time": row[3]
        }
        for row in cursor.fetchall()
    ]

    conn.close()
    return jsonify(slots)


# run the search, filtering, sorting and priority queue algorithms
@app.route("/api/recommendations")
def get_recommendations():
    specialty = request.args.get("specialty")
    appointment_date = request.args.get("date")
    time_of_day = request.args.get("time_of_day")
    preferred_time = request.args.get("preferred_time")

    if not specialty:
        return jsonify({"error": "Please select a specialty."}), 400

    ranked = find_best_appointments(
        specialty,
        appointment_date,
        time_of_day,
        preferred_time
    )

    # put the ranked appointments into the binary heap
    queue = AppointmentPriorityQueue()

    for appointment in ranked:
        queue.insert(appointment)

    results = []

    while not queue.is_empty():
        appointment = queue.remove()
        slot = appointment["slot"]
        doctor = appointment["doctor"]

        results.append({
            "slot_id": slot["slot_id"],
            "doctor_id": doctor["doctor_id"],
            "doctor": doctor["name"],
            "specialty": doctor["specialty"],
            "date": slot["appointment_date"],
            "time": slot["start_time"],
            "end_time": slot["end_time"],
            "score": appointment["score"]
        })

    return jsonify(results)


# book an appointment
@app.route("/api/book", methods=["POST"])
def book():
    data = request.get_json(silent=True) or {}

    slot_id = data.get("slot_id")
    patient_name = data.get("patient_name")

    if not slot_id or not patient_name:
        return jsonify({
            "success": False,
            "error": "Slot ID and patient name are required."
        }), 400

    success = db.book_appointment(slot_id, patient_name)

    if not success:
        return jsonify({
            "success": False,
            "error": "This appointment could not be booked. It may already be taken."
        }), 400

    return jsonify({
        "success": True,
        "message": "Appointment booked successfully."
    })


# show appointments saved in SQLite
@app.route("/api/appointments")
def get_appointments():
    conn = db.connect_db()

    cursor = conn.execute("""
        SELECT
            appointments.appointment_id,
            appointments.patient_name,
            doctors.name,
            doctors.specialty,
            appointment_slots.appointment_date,
            appointment_slots.start_time,
            appointment_slots.end_time,
            appointments.status
        FROM appointments
        JOIN appointment_slots
            ON appointments.slot_id = appointment_slots.slot_id
        JOIN doctors
            ON appointment_slots.doctor_id = doctors.doctor_id
        ORDER BY appointment_slots.appointment_date,
                 appointment_slots.start_time
    """)

    appointments = [
        {
            "appointment_id": row[0],
            "patient_name": row[1],
            "doctor": row[2],
            "specialty": row[3],
            "date": row[4],
            "time": row[5],
            "end_time": row[6],
            "status": row[7]
        }
        for row in cursor.fetchall()
    ]

    conn.close()
    return jsonify(appointments)


# cancel an existing appointment
@app.route("/api/cancel/<int:appointment_id>", methods=["POST"])
def cancel(appointment_id):
    success = db.cancel_appointment(appointment_id)

    if not success:
        return jsonify({
            "success": False,
            "error": "Appointment could not be cancelled."
        }), 400

    return jsonify({
        "success": True,
        "message": "Appointment cancelled successfully."
    })


if __name__ == "__main__":
    app.run(debug=True)
