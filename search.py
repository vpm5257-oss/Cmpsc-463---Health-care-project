# Algorithm 1: Linear Search
# This algorithm finds doctors who have the specialty requested by the patient.

# Pseudocode:
# 1. Create an empty list to store matching doctors.
# 2. Go through each doctor in the list.
# 3. Check if the doctor's specialty matches the requested specialty.
# 4. Add the doctor to the results if the specialty matches.
# 5. Return the list of matching doctors.

# Time complexity: O(n)
# Every doctor is checked one time.

# Space complexity: O(k)
# Extra space is used to store the k matching doctors.


# This function finds all doctors with the requested specialty.
def linear_search_doctors(doctors, specialty):
    """Find all doctors with the requested specialty."""

    # Remove extra spaces and convert the specialty to lowercase.
    # This allows the search to ignore capital letters.
    target = specialty.strip().lower()

    # Create an empty list to store matching doctors.
    results = []

    # Go through each doctor one at a time.
    for doctor in doctors:

        # Convert the doctor's specialty to lowercase and compare it
        # with the specialty requested by the patient.
        if doctor["specialty"].lower() == target:

            # Add the doctor to the results if the specialty matches.
            results.append(doctor)

    # Return the list of all matching doctors.
    # If no doctors match, an empty list is returned.
    return results