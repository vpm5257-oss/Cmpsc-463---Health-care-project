import os
import tempfile
import unittest
from datetime import datetime, timedelta

import healthcare_database as hc


class HealthcareTests(unittest.TestCase):

    def setUp(self):
        # create a separate database for each test
        temp_file = tempfile.NamedTemporaryFile(delete=False)
        self.test_database = temp_file.name
        temp_file.close()

        self.original_database = hc.DATABASE
        hc.DATABASE = self.test_database

        # add doctors and appointment slots
        hc.create_database()
        hc.insert_doctors()
        hc.generate_appointment_slots(days=14)

        # find a future slot to use in the tests
        conn = hc.connect_db()
        cursor = conn.cursor()

        now = datetime.now()
        today = now.date().isoformat()
        current_time = now.strftime("%H:%M")

        cursor.execute("""
            SELECT slot_id
            FROM appointment_slots
            WHERE status = 'Available'
              AND (
                  appointment_date > ?
                  OR (appointment_date = ? AND start_time > ?)
              )
            ORDER BY appointment_date, start_time
            LIMIT 1
        """, (today, today, current_time))

        result = cursor.fetchone()
        conn.close()

        self.assertIsNotNone(result)
        self.slot_id = result[0]

    def tearDown(self):
        # restore the original database after each test
        hc.DATABASE = self.original_database

        if os.path.exists(self.test_database):
            os.remove(self.test_database)

    def get_appointment_id(self):
        """get the id of the test booking."""
        conn = hc.connect_db()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT appointment_id
            FROM appointments
            WHERE slot_id = ? AND status = 'Booked'
        """, (self.slot_id,))

        result = cursor.fetchone()
        conn.close()

        return result[0] if result else None

    def get_slot_status(self):
        """check the current status of the test slot."""
        conn = hc.connect_db()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT status
            FROM appointment_slots
            WHERE slot_id = ?
        """, (self.slot_id,))

        result = cursor.fetchone()
        conn.close()

        return result[0] if result else None

    def test_successful_booking(self):
        # check that an available slot can be booked
        result = hc.book_appointment(self.slot_id, "John Smith")

        self.assertTrue(result)
        self.assertEqual(self.get_slot_status(), "Booked")

    def test_double_booking_rejected(self):
        # check that a booked slot cannot be booked again
        first_booking = hc.book_appointment(self.slot_id, "John Smith")
        second_booking = hc.book_appointment(self.slot_id, "Jane Smith")

        self.assertTrue(first_booking)
        self.assertFalse(second_booking)

    def test_successful_cancellation(self):
        # book and then cancel an appointment
        hc.book_appointment(self.slot_id, "John Smith")
        appointment_id = self.get_appointment_id()

        result = hc.cancel_appointment(appointment_id)

        self.assertTrue(result)

    def test_double_cancellation_rejected(self):
        # check that an appointment cannot be cancelled twice
        hc.book_appointment(self.slot_id, "John Smith")
        appointment_id = self.get_appointment_id()

        first_cancellation = hc.cancel_appointment(appointment_id)
        second_cancellation = hc.cancel_appointment(appointment_id)

        self.assertTrue(first_cancellation)
        self.assertFalse(second_cancellation)

    def test_invalid_appointment_id_rejected(self):
        # check that an invalid appointment id is rejected
        result = hc.cancel_appointment(-1)

        self.assertFalse(result)

    def test_empty_patient_name_rejected(self):
        # check that a booking needs a patient name
        result = hc.book_appointment(self.slot_id, "")

        self.assertFalse(result)

    def test_whitespace_patient_name_rejected(self):
        # check that spaces alone are not accepted as a name
        result = hc.book_appointment(self.slot_id, "     ")

        self.assertFalse(result)

    def test_nonexistent_slot_rejected(self):
        # check that a slot that does not exist cannot be booked
        result = hc.book_appointment(-1, "John Smith")

        self.assertFalse(result)

    def test_past_appointment_rejected(self):
        # add a past slot to test the booking restriction
        conn = hc.connect_db()
        cursor = conn.cursor()

        yesterday = (datetime.now().date() - timedelta(days=1)).isoformat()

        cursor.execute("""
            INSERT INTO appointment_slots
            (doctor_id, appointment_date, start_time, end_time, status)
            VALUES (?, ?, ?, ?, 'Available')
        """, (1, yesterday, "09:00", "09:30"))

        past_slot_id = cursor.lastrowid
        conn.commit()
        conn.close()

        result = hc.book_appointment(past_slot_id, "John Smith")

        self.assertFalse(result)

    def test_cancelled_slot_becomes_available(self):
        # check that cancelling a booking frees up its slot
        hc.book_appointment(self.slot_id, "John Smith")
        appointment_id = self.get_appointment_id()

        hc.cancel_appointment(appointment_id)

        self.assertEqual(self.get_slot_status(), "Available")


if __name__ == "__main__":
    unittest.main(verbosity=2)
