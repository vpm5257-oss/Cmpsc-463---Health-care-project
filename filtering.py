# Algorithm 2: Filtering
# This algorithm finds appointment slots that match the patient's request.

# An appointment slot must meet the following conditions:
# 1. The appointment must be available.
# 2. The doctor must have the requested specialty.
# 3. The appointment must not have already started.
# 4. The appointment must match the preferred date if one is given.
# 5. The appointment must match the preferred time of day if one is given.

# Pseudocode:
# 1. Create an empty list to store suitable appointments.
# 2. Go through every appointment slot.
# 3. Check if the appointment meets all the conditions.
# 4. Skip the appointment if any condition is not met.
# 5. Add the appointment to the results if all conditions are met.
# 6. Return the list of suitable appointments.

# Time complexity: O(n) for checking the appointment slots.
# Each appointment slot is checked one time.

# Space complexity: O(k) for storing the matching appointments.
# Additional space is also used to store the doctor IDs.


# This function finds which part of the day an appointment starts in.
def get_time_of_day(start_time):
    """Convert a time into morning, afternoon or evening."""

    # Split the time at the colon and get the hour.
    # For example, 09:30 becomes 9.
    hour = int(start_time.split(":")[0])

    # Any time before 12 PM is considered morning.
    if hour < 12:
        return "morning"

    # Any time from 12 PM to before 5 PM is considered afternoon.
    if hour < 17:
        return "afternoon"

    # Any time from 5 PM or later is considered evening.
    return "evening"


# This function filters appointments based on the patient's preferences.
def filter_slots(slots, doctors, now, date=None, time_of_day=None):
    """Keep only the appointments that match the patient's request."""

    # Store the matching doctor IDs in a set.
    # A set allows the program to check doctor IDs quickly.
    doctor_ids = {doctor["doctor_id"] for doctor in doctors}

    # Create an empty list to store suitable appointments.
    results = []

    # Go through every appointment slot one at a time.
    for slot in slots:

        # Check if the appointment is available.
        # Skip the appointment if it is not available.
        if slot["status"] != "Available":
            continue

        # Check if the appointment belongs to a matching doctor.
        # Skip the appointment if the doctor is not in the set.
        if slot["doctor_id"] not in doctor_ids:
            continue

        # Combine the appointment date and start time.
        # Compare it with the current date and time.
        # Skip the appointment if it has already started.
        if f'{slot["appointment_date"]} {slot["start_time"]}' <= now:
            continue

        # Check if the patient selected a preferred date.
        # Skip the appointment if the date does not match.
        if date and slot["appointment_date"] != date:
            continue

        # Check if the patient selected a preferred time of day.
        # Use the get_time_of_day function to check the appointment time.
        # Skip the appointment if the time of day does not match.
        if time_of_day and get_time_of_day(slot["start_time"]) != time_of_day:
            continue

        # The appointment has passed all the conditions.
        # Add it to the list of suitable appointments.
        results.append(slot)

    # Return all appointments that match the patient's request.
    return results