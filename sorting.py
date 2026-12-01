# Algorithm 3: Ranking and Merge Sort
# This algorithm gives each appointment a score.
# It then uses merge sort to arrange appointments from best to worst.

# The appointment score is calculated using:
# Score = 50T + 30E + 20D

# T represents the patient's preferred time.
# T is 1 if the appointment is within 30 minutes of the preferred time.
# Otherwise, T is 0.

# E represents how early the appointment is.
# The earliest appointment receives a value of 1.
# The latest appointment receives a value of 0.
# Other appointments receive a value between 0 and 1.

# D represents the distance to the clinic.
# The closest clinic receives a value of 1.
# The farthest clinic receives a value of 0.
# The database currently does not have distance information.
# Therefore, D is currently 0.

# If two appointments have the same score,
# the earlier appointment is placed first.

# Merge Sort Pseudocode:
# 1. Check if the list has zero or one item.
# 2. If it does, the list is already sorted.
# 3. Divide the list into two halves.
# 4. Sort the left half using merge sort.
# 5. Sort the right half using merge sort.
# 6. Combine both sorted halves.
# 7. Return the final sorted list.

# Merge sort time complexity: O(n log n)
# The list is divided into smaller lists and then combined.

# Merge sort space complexity: O(n)
# Extra space is needed to store the lists during merging.


# Import datetime to work with appointment dates and times.
from datetime import datetime


# This function converts a time into minutes after midnight.
def to_minutes(start_time):
    """Convert a time like 09:30 into 570 minutes."""

    # Separate the hours and minutes using the colon.
    hours, minutes = start_time.split(":")

    # Convert the hours into minutes and add the remaining minutes.
    # For example, 9 hours and 30 minutes becomes 570 minutes.
    return int(hours) * 60 + int(minutes)


# This function combines the appointment date and time.
def slot_datetime(slot):
    """Combine the appointment date and start time."""

    # Convert the date and time into a datetime object.
    # This makes it easier to compare appointment dates and times.
    return datetime.strptime(f'{slot["appointment_date"]} {slot["start_time"]}', "%Y-%m-%d %H:%M")


# This function calculates a score for every appointment.
def score_slots(slots, doctors, preferred_time=None):
    """Calculate appointment scores using 50T + 30E + 20D."""

    # Return an empty list if there are no appointment slots.
    if not slots:
        return []

    # Create a dictionary that connects each doctor ID to its doctor.
    # This allows the program to find a doctor's information quickly.
    doctor_by_id = {doctor["doctor_id"]: doctor for doctor in doctors}

    # Find the earliest appointment from the available slots.
    earliest = min(slot_datetime(s) for s in slots)

    # Find the latest appointment from the available slots.
    latest = max(slot_datetime(s) for s in slots)

    # Calculate the total time difference between the earliest
    # and latest appointments in seconds.
    total_range = (latest - earliest).total_seconds()

    # Collect the distance information from doctors who have it.
    # Doctors without distance information are ignored.
    distances = [d["distance_miles"] for d in doctors if d.get("distance_miles") is not None]

    # Create an empty list to store appointments with their scores.
    scored = []

    # Go through each available appointment.
    for slot in slots:

        # Find the doctor connected to the current appointment.
        doctor = doctor_by_id[slot["doctor_id"]]

        # Start the preferred time score at 0.
        t = 0

        # Check if the patient entered a preferred time.
        # Convert both times into minutes and find their difference.
        # Give the appointment a value of 1 if the difference
        # is 30 minutes or less.
        if preferred_time and abs(to_minutes(slot["start_time"]) - to_minutes(preferred_time)) <= 30:
            t = 1

        # Calculate the score based on how early the appointment is.

        # If all appointments have the same date and time,
        # give the appointment the highest possible E value.
        # This also prevents division by zero.
        if total_range == 0:
            e = 1.0

        else:
            # Calculate how early the appointment is compared
            # with the latest available appointment.
            # Earlier appointments receive higher values.
            e = (latest - slot_datetime(slot)).total_seconds() / total_range

        # Start the distance score at 0.
        d = 0.0

        # Check if distance information is available for the doctor.
        if distances and doctor.get("distance_miles") is not None:

            # Find the shortest and longest clinic distances.
            low, high = min(distances), max(distances)

            # Give closer clinics a higher distance score.
            # If all distances are the same, give a value of 1.
            d = 1.0 if high == low else (high - doctor["distance_miles"]) / (high - low)

        # Calculate the final appointment score.
        # Preferred time is worth up to 50 points.
        # Earlier appointments are worth up to 30 points.
        # Clinic distance is worth up to 20 points.
        score = 50 * t + 30 * e + 20 * d

        # Store the appointment, doctor information and calculated scores.
        # Round the E, D and final score values to two decimal places.
        scored.append({"slot": slot, "doctor": doctor, "T": t,
                       "E": round(e, 2), "D": round(d, 2), "score": round(score, 2)})

    # Return the list of appointments with their calculated scores.
    return scored


# This function compares two appointments.
# It decides which appointment should appear first.
def comes_first(a, b):
    """Decide which appointment should be placed first."""

    # Check if the two appointments have different scores.
    if a["score"] != b["score"]:

        # Return True if appointment a has a higher score.
        # The appointment with the higher score should come first.
        return a["score"] > b["score"]

    # If both appointments have the same score,
    # place the appointment with the earlier date and time first.
    return slot_datetime(a["slot"]) <= slot_datetime(b["slot"])


# This function combines two sorted lists into one sorted list.
def merge(left, right):
    """Combine two sorted appointment lists."""

    # Create an empty list to store the combined appointments.
    result = []

    # Start both list positions at 0.
    # i keeps track of the position in the left list.
    # j keeps track of the position in the right list.
    i = j = 0

    # Continue comparing appointments while both lists have items.
    while i < len(left) and j < len(right):

        # Compare the current appointment from each list.
        # Check if the appointment from the left list should come first.
        if comes_first(left[i], right[j]):

            # Add the appointment from the left list.
            result.append(left[i])

            # Move to the next appointment in the left list.
            i += 1

        else:

            # Add the appointment from the right list.
            result.append(right[j])

            # Move to the next appointment in the right list.
            j += 1

    # Add any remaining appointments from the left list.
    result.extend(left[i:])

    # Add any remaining appointments from the right list.
    result.extend(right[j:])

    # Return the combined and sorted list.
    return result


# This function sorts appointments using the merge sort algorithm.
def merge_sort(items):
    """Sort appointments by dividing and combining lists."""

    # Check if the list has zero or one item.
    # A list with zero or one item is already sorted.
    # This is the stopping condition for recursion.
    if len(items) <= 1:
        return items

    # Find the middle position of the list.
    # Integer division is used to get a whole number.
    middle = len(items) // 2

    # Divide the list into two halves.
    # Call merge_sort again to sort the left half.
    left = merge_sort(items[:middle])

    # Call merge_sort again to sort the right half.
    right = merge_sort(items[middle:])

    # Combine the two sorted halves using the merge function.
    # Return the final sorted list.
    return merge(left, right)


# This function combines appointment scoring and merge sort.
def rank_appointments(slots, doctors, preferred_time=None):
    """Calculate scores and sort appointments from best to worst."""

    # First, calculate a score for every appointment.
    # Next, use merge sort to arrange the appointments.
    # Return the appointments with the highest scores first.
    return merge_sort(score_slots(slots, doctors, preferred_time))