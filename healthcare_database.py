import sqlite3
from datetime import datetime, timedelta, date

DATABASE = "healthcare.db"

def connect_db():
    """connect to the database."""
    conn = sqlite3.connect(DATABASE)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def create_database():
    """create the database tables."""
    conn = connect_db()
    cursor = conn.cursor()

    # store each doctor's information and work schedule
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS doctors (
            doctor_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            specialty TEXT NOT NULL,
            start_time TEXT NOT NULL,
            end_time TEXT NOT NULL,
            working_days TEXT NOT NULL
        )
    """)

    # store the appointment times for each doctor
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS appointment_slots (
            slot_id INTEGER PRIMARY KEY AUTOINCREMENT,
            doctor_id INTEGER NOT NULL,
            appointment_date TEXT NOT NULL,
            start_time TEXT NOT NULL,
            end_time TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Available'
                CHECK(status IN ('Available', 'Booked')),
            FOREIGN KEY (doctor_id) REFERENCES doctors(doctor_id),
            UNIQUE (doctor_id, appointment_date, start_time)
        )
    """)

    # keep track of patient bookings and cancellations
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS appointments (
            appointment_id INTEGER PRIMARY KEY AUTOINCREMENT,
            slot_id INTEGER NOT NULL,
            patient_name TEXT NOT NULL,
            booking_date TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Booked'
                CHECK(status IN ('Booked', 'Cancelled')),
            FOREIGN KEY (slot_id) REFERENCES appointment_slots(slot_id)
        )
    """)

    # prevent two active bookings from using the same slot
    cursor.execute("""
        CREATE UNIQUE INDEX IF NOT EXISTS one_active_appointment_per_slot
        ON appointments(slot_id)
        WHERE status = 'Booked'
    """)

    conn.commit()
    conn.close()


# fictional doctors and their working schedules
DOCTORS = [
    ("Dr. James Wilson", "Cardiology", "09:00", "17:00", "0,1,2,3,4"),
    ("Dr. Emily Carter", "Dermatology", "08:00", "16:00", "0,1,2,3,4"),
    ("Dr. Michael Brown", "Neurology", "10:00", "18:00", "0,1,2,3,4"),
    ("Dr. Sophia Martinez", "Pediatrics", "09:00", "15:00", "0,1,2,3,4"),
    ("Dr. Daniel Anderson", "Orthopedics", "08:00", "16:00", "0,1,2,3,4"),
    ("Dr. Olivia Taylor", "Gynecology", "09:00", "17:00", "0,1,2,3,4"),
    ("Dr. William Thomas", "Ophthalmology", "10:00", "18:00", "0,1,2,3,4"),
    ("Dr. Ava Robinson", "Psychiatry", "09:00", "17:00", "0,1,2,3,4"),
    ("Dr. Ethan Clark", "General Medicine", "08:00", "16:00", "0,1,2,3,4"),
    ("Dr. Isabella Lewis", "Endocrinology", "10:00", "16:00", "0,1,2,3,4"),
    ("Dr. Noah Walker", "Dentistry", "09:00", "17:00", "0,1,2,3,4"),
    ("Dr. Mia Hall", "ENT", "08:00", "14:00", "0,1,2,3,4"),

    # more doctors so most specialties have more than one doctor
    # working days: 0 = Monday ... 4 = Friday, 5 = Saturday
    ("Dr. Grace Kim", "Cardiology", "12:00", "20:00", "0,1,2,3,4"),
    ("Dr. Henry Patel", "Cardiology", "08:00", "12:00", "1,3"),
    ("Dr. Lily Nguyen", "Dermatology", "13:00", "19:00", "0,2,4"),
    ("Dr. Samuel Reed", "Neurology", "08:00", "14:00", "0,1,2,3"),
    ("Dr. Chloe Bennett", "Pediatrics", "08:00", "16:00", "0,1,2,3,4,5"),
    ("Dr. Lucas Moore", "Pediatrics", "14:00", "20:00", "0,1,2,3,4"),
    ("Dr. Benjamin Scott", "Orthopedics", "10:00", "18:00", "1,2,3,4,5"),
    ("Dr. Hannah Lee", "Gynecology", "12:00", "19:00", "0,2,4"),
    ("Dr. Jack Turner", "Ophthalmology", "08:00", "13:00", "0,1,2,3,4"),
    ("Dr. Zoe Adams", "Psychiatry", "13:00", "21:00", "0,1,2,3"),
    ("Dr. Owen Hughes", "General Medicine", "07:00", "15:00", "0,1,2,3,4"),
    ("Dr. Ella Rivera", "General Medicine", "15:00", "21:00", "0,1,2,3,4"),
    ("Dr. Liam Foster", "General Medicine", "09:00", "13:00", "5"),
    ("Dr. Aria Collins", "Endocrinology", "08:00", "14:00", "1,3"),
    ("Dr. Ryan Murphy", "Dentistry", "08:00", "16:00", "0,1,2,3,4"),
    ("Dr. Nora Price", "Dentistry", "12:00", "20:00", "2,3,4,5"),
    ("Dr. Caleb Ward", "ENT", "11:00", "19:00", "0,1,2,3,4"),
    ("Dr. Victoria Brooks", "Urology", "09:00", "17:00", "0,1,2,3,4"),
    ("Dr. Julian Ross", "Oncology", "08:00", "16:00", "0,1,3"),
    ("Dr. Maya Jenkins", "Oncology", "10:00", "18:00", "2,4"),

    # even more doctors so every specialty has 4 doctors
    ("Dr. Adrian Hayes", "Cardiology", "07:00", "13:00", "0,2,4,5"),
    ("Dr. Leah Morgan", "Dentistry", "10:00", "18:00", "0,1,3"),
    ("Dr. Nathan Cooper", "Dermatology", "09:00", "17:00", "1,2,3,4"),
    ("Dr. Ruby Sanders", "Dermatology", "10:00", "14:00", "5"),
    ("Dr. Elijah Perry", "ENT", "09:00", "17:00", "1,3,5"),
    ("Dr. Stella Howard", "ENT", "13:00", "20:00", "0,2,4"),
    ("Dr. Gabriel Torres", "Endocrinology", "09:00", "17:00", "0,2,4"),
    ("Dr. Audrey Flores", "Endocrinology", "12:00", "19:00", "1,2,3"),
    ("Dr. Leo Ramirez", "Gynecology", "08:00", "14:00", "1,3,5"),
    ("Dr. Violet Bryant", "Gynecology", "10:00", "18:00", "0,1,2,3,4"),
    ("Dr. Isaac Russell", "Neurology", "13:00", "20:00", "1,2,3,4"),
    ("Dr. Penelope Griffin", "Neurology", "09:00", "15:00", "0,2,4,5"),
    ("Dr. Thomas Butler", "Oncology", "09:00", "17:00", "0,1,2,3,4"),
    ("Dr. Claire Simmons", "Oncology", "12:00", "18:00", "1,3,5"),
    ("Dr. Wyatt Foster", "Ophthalmology", "09:00", "17:00", "1,2,3,4,5"),
    ("Dr. Hazel Powell", "Ophthalmology", "13:00", "19:00", "0,2,4"),
    ("Dr. Dylan Long", "Orthopedics", "07:00", "15:00", "0,1,2,3,4"),
    ("Dr. Aurora Patterson", "Orthopedics", "12:00", "20:00", "0,2,4"),
    ("Dr. Jacob Barnes", "Pediatrics", "10:00", "18:00", "1,2,3,4,5"),
    ("Dr. Lucy Henderson", "Psychiatry", "08:00", "16:00", "0,1,2,3,4"),
    ("Dr. Miles Coleman", "Psychiatry", "10:00", "15:00", "4,5"),
    ("Dr. Sarah Jenkins", "Urology", "08:00", "14:00", "0,1,2,3"),
    ("Dr. Connor Bell", "Urology", "12:00", "20:00", "1,2,3,4"),
    ("Dr. Naomi Wood", "Urology", "09:00", "13:00", "5")
]


def insert_doctors():
    """add doctors to the database."""
    conn = connect_db()
    cursor = conn.cursor()

    # ignore doctors that are already in the database
    cursor.executemany("""
        INSERT OR IGNORE INTO doctors
        (name, specialty, start_time, end_time, working_days)
        VALUES (?, ?, ?, ?, ?)
    """, DOCTORS)

    conn.commit()
    conn.close()


def generate_appointment_slots(days=14):
    """create 30-minute appointment slots for each doctor."""
    if not isinstance(days, int) or days < 1:
        raise ValueError("days must be a positive integer")

    conn = connect_db()
    cursor = conn.cursor()

    # get the doctors and their schedules
    cursor.execute("SELECT * FROM doctors")
    doctors = cursor.fetchall()

    now = datetime.now()

    for doctor in doctors:
        doctor_id = doctor[0]
        start_time = datetime.strptime(doctor[3], "%H:%M")
        end_time = datetime.strptime(doctor[4], "%H:%M")
        working_days = [int(day) for day in doctor[5].split(",")]

        # create slots for the selected number of days
        for day_offset in range(days):
            appointment_day = date.today() + timedelta(days=day_offset)

            # skip days when the doctor is not working
            if appointment_day.weekday() not in working_days:
                continue

            current_time = start_time

            # split working hours into 30-minute slots
            while current_time + timedelta(minutes=30) <= end_time:
                slot_start = current_time
                slot_end = current_time + timedelta(minutes=30)

                slot_datetime = datetime.combine(
                    appointment_day,
                    slot_start.time()
                )

                # skip appointment times that have already passed
                if slot_datetime > now:
                    cursor.execute("""
                        INSERT OR IGNORE INTO appointment_slots
                        (doctor_id, appointment_date, start_time, end_time)
                        VALUES (?, ?, ?, ?)
                    """, (
                        doctor_id,
                        appointment_day.isoformat(),
                        slot_start.strftime("%H:%M"),
                        slot_end.strftime("%H:%M")
                    ))

                current_time = slot_end

    conn.commit()
    conn.close()


def display_doctors():
    """show all doctors and their specialties."""
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT doctor_id, name, specialty, start_time, end_time
        FROM doctors
        ORDER BY doctor_id
    """)

    doctors = cursor.fetchall()
    conn.close()

    print("\n--- available doctors ---")

    for doctor in doctors:
        print(
            f"id: {doctor[0]} | {doctor[1]} | {doctor[2]} | "
            f"{doctor[3]} - {doctor[4]}"
        )

    return doctors


def display_available_slots(doctor_id):
    """show future available slots for a selected doctor."""
    conn = connect_db()
    cursor = conn.cursor()

    now = datetime.now()
    today = date.today().isoformat()
    current_time = now.strftime("%H:%M")

    # only show slots that are still available and have not started
    cursor.execute("""
        SELECT slot_id, appointment_date, start_time, end_time
        FROM appointment_slots
        WHERE doctor_id = ?
          AND status = 'Available'
          AND (
              appointment_date > ?
              OR (appointment_date = ? AND start_time > ?)
          )
        ORDER BY appointment_date, start_time
    """, (doctor_id, today, today, current_time))

    slots = cursor.fetchall()
    conn.close()

    print(f"\n--- available slots for doctor {doctor_id} ---")

    for slot in slots:
        print(
            f"slot id: {slot[0]} | date: {slot[1]} | "
            f"time: {slot[2]} - {slot[3]}"
        )

    return slots


def book_appointment(slot_id, patient_name):
    """book an available appointment slot."""
    # make sure the patient entered a valid name
    if not isinstance(patient_name, str) or not patient_name.strip():
        print("booking failed: enter a valid patient name.")
        return False

    conn = connect_db()

    try:
        # lock the database while checking and booking the slot
        conn.execute("BEGIN IMMEDIATE")
        cursor = conn.cursor()

        cursor.execute("""
            SELECT appointment_date, start_time, status
            FROM appointment_slots
            WHERE slot_id = ?
        """, (slot_id,))

        slot = cursor.fetchone()

        # check that the slot exists
        if slot is None:
            conn.rollback()
            return False

        appointment_date, start_time, status = slot

        # make sure the slot has not already been booked
        if status != "Available":
            conn.rollback()
            return False

        # make sure the appointment is in the future
        slot_datetime = datetime.strptime(
            f"{appointment_date} {start_time}",
            "%Y-%m-%d %H:%M"
        )

        if slot_datetime <= datetime.now():
            conn.rollback()
            return False

        # change the slot status to booked
        cursor.execute("""
            UPDATE appointment_slots
            SET status = 'Booked'
            WHERE slot_id = ? AND status = 'Available'
        """, (slot_id,))

        if cursor.rowcount != 1:
            conn.rollback()
            return False

        # save the patient's booking
        cursor.execute("""
            INSERT INTO appointments
            (slot_id, patient_name, booking_date, status)
            VALUES (?, ?, ?, 'Booked')
        """, (
            slot_id,
            patient_name.strip(),
            datetime.now().isoformat(timespec="seconds")
        ))

        conn.commit()
        print("appointment booked successfully.")
        return True

    except sqlite3.Error:
        conn.rollback()
        return False

    finally:
        conn.close()


def cancel_appointment(appointment_id):
    """cancel a booking and make its slot available again."""
    conn = connect_db()

    try:
        conn.execute("BEGIN IMMEDIATE")
        cursor = conn.cursor()

        cursor.execute("""
            SELECT slot_id
            FROM appointments
            WHERE appointment_id = ? AND status = 'Booked'
        """, (appointment_id,))

        appointment = cursor.fetchone()

        # check that the booking exists and is still active
        if appointment is None:
            conn.rollback()
            return False

        slot_id = appointment[0]

        # update the booking status
        cursor.execute("""
            UPDATE appointments
            SET status = 'Cancelled'
            WHERE appointment_id = ? AND status = 'Booked'
        """, (appointment_id,))

        # free up the appointment slot
        cursor.execute("""
            UPDATE appointment_slots
            SET status = 'Available'
            WHERE slot_id = ?
        """, (slot_id,))

        conn.commit()
        print("appointment cancelled successfully.")
        return True

    except sqlite3.Error:
        conn.rollback()
        return False

    finally:
        conn.close()


def display_appointments():
    """show all appointments and their current status."""
    conn = connect_db()
    cursor = conn.cursor()

    # connect the tables to show the patient and doctor details together
    cursor.execute("""
        SELECT
            appointments.appointment_id,
            appointments.patient_name,
            doctors.name,
            doctors.specialty,
            appointment_slots.appointment_date,
            appointment_slots.start_time,
            appointments.status
        FROM appointments
        JOIN appointment_slots
            ON appointments.slot_id = appointment_slots.slot_id
        JOIN doctors
            ON appointment_slots.doctor_id = doctors.doctor_id
        ORDER BY appointment_slots.appointment_date,
                 appointment_slots.start_time
    """)

    appointments = cursor.fetchall()
    conn.close()

    print("\n--- all appointments ---")

    for appointment in appointments:
        print(
            f"appointment id: {appointment[0]} | "
            f"patient: {appointment[1]} | doctor: {appointment[2]} | "
            f"specialty: {appointment[3]} | date: {appointment[4]} | "
            f"time: {appointment[5]} | status: {appointment[6]}"
        )

    return appointments


if __name__ == "__main__":
    create_database()
    insert_doctors()
    generate_appointment_slots(days=14)

    display_doctors()
    display_available_slots(1)
