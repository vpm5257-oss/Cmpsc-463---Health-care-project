# Smart Healthcare Appointment Scheduler

# This program helps patients find, book, view and cancel appointments.
# It uses three algorithms together with the healthcare database.

# Algorithm 1: Linear Search
# Finds doctors who have the specialty requested by the patient.

# Algorithm 2: Filtering
# Finds available appointments that match the patient's preferences.

# Algorithm 3: Ranking and Merge Sort
# Gives each appointment a score and places the best appointments first.

# The patient can select an appointment from the recommended list.
# The selected appointment is then booked in the database.

# To run this program, type python main.py in the terminal.


# Import datetime to work with dates and times.
from datetime import datetime

# Import the healthcare database file as db.
# This allows us to use functions from the database file.
import healthcare_database as db

# Import the linear search algorithm from search.py.
from search import linear_search_doctors

# Import the filtering algorithm from filtering.py.
from filtering import filter_slots

# Import the ranking and merge sort algorithm from sorting.py.
from sorting import rank_appointments

# Set the maximum number of recommended appointments to display.
RESULTS_TO_SHOW = 10


# This function reads information from a database table.
def load_table(table):
    """read a whole table from the database as a list of dictionaries."""

    # Open a connection to the healthcare database.
    conn = db.connect_db()

    # Select all rows and columns from the requested table.
    cursor = conn.execute(f"SELECT * FROM {table}")

    # Get the names of all columns in the database table.
    columns = [column[0] for column in cursor.description]

    # Get all rows from the database table.
    # Match each column name with its value using zip.
    # Convert each row into a dictionary.
    # This makes it easier to access information using column names.
    rows = [dict(zip(columns, row)) for row in cursor.fetchall()]

    # Close the database connection after reading the information.
    conn.close()

    # Return all rows from the requested table.
    return rows


# This function uses all three algorithms to find the best appointments.
def find_best_appointments(specialty, date=None, time_of_day=None, preferred_time=None):
    """run the three algorithms on the database data."""

    # Load all doctors from the doctors table.
    doctors = load_table("doctors")

    # Load all appointment slots from the appointment_slots table.
    slots = load_table("appointment_slots")

    # Get the current date and time.
    # This is used to remove appointments that have already started.
    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    # Step 1: Linear Search
    # Search through all doctors in the database.
    # Keep only the doctors with the requested specialty.
    matching_doctors = linear_search_doctors(doctors, specialty)

    # Step 2: Filtering
    # Keep only available appointments from matching doctors.
    # Check the patient's preferred date and time of day.
    # Remove appointments that have already started.
    suitable_slots = filter_slots(slots, matching_doctors, now, date, time_of_day)

    # Step 3: Ranking and Merge Sort
    # Calculate a score for each suitable appointment.
    # Use merge sort to place the highest scoring appointments first.
    ranked = rank_appointments(suitable_slots, matching_doctors, preferred_time)

    # Display how many doctors were checked during linear search.
    # Also display how many doctors matched the requested specialty.
    print(f"\n  Step 1 - Linear Search: checked {len(doctors)} doctors, "
          f"{len(matching_doctors)} match '{specialty}'")

    # Display how many appointment slots were checked.
    # Also display how many appointments passed the filtering conditions.
    print(f"  Step 2 - Filtering:     checked {len(slots)} slots, "
          f"{len(suitable_slots)} are suitable")

    # Display how many appointments were ranked using merge sort.
    print(f"  Step 3 - Merge Sort:    ranked {len(ranked)} slots by score")

    # Return the final list of ranked appointments.
    return ranked


# This function displays a numbered list of choices.
# It allows the user to select one of the available options.
def ask_choice(prompt, options):
    """show a numbered list and return the option the user picks."""

    # Go through each option in the list.
    # Start numbering the options from 1 instead of 0.
    for number, option in enumerate(options, 1):

        # Display the option number and its name.
        print(f"  {number}. {option}")

    # Keep asking until the user enters a valid option.
    while True:

        # Get the user's answer and remove extra spaces.
        answer = input(prompt).strip()

        # Check if the answer contains only numbers.
        # Also check if the number is within the available options.
        if answer.isdigit() and 1 <= int(answer) <= len(options):

            # Convert the answer into an integer.
            # Subtract 1 because Python list positions start at 0.
            # Return the option selected by the user.
            return options[int(answer) - 1]

        # Display an error message if the user enters an invalid option.
        print("  Please enter one of the numbers above.")


# This function asks the user for an optional preference.
# The user can leave the answer empty if they have no preference.
def ask_optional(prompt, check, error):
    """ask for a value. pressing enter means any."""

    # Keep asking until the user enters a valid answer.
    while True:

        # Get the user's answer and remove extra spaces.
        answer = input(prompt).strip()

        # Check if the user pressed Enter without typing anything.
        # Return None because the user has no preference.
        if answer == "":
            return None

        # Use the given checking function to check the answer.
        if check(answer):

            # Return the answer if it is valid.
            return answer

        # Display the given error message if the answer is invalid.
        print(f"  {error}")


# This function checks if the user entered a valid date.
def valid_date(text):
    """check that the date looks like YYYY-MM-DD."""

    # Try to convert the entered text into a date.
    try:

        # Check the date using the year, month and day format.
        datetime.strptime(text, "%Y-%m-%d")

        # Return True if the date is valid.
        return True

    # Catch the error if the entered date is invalid.
    except ValueError:

        # Return False so the user can enter another date.
        return False


# This function checks if the user entered a valid time.
def valid_time(text):
    """check that the time looks like HH:MM."""

    # Try to convert the entered text into a time.
    try:

        # Check the time using the hour and minute format.
        datetime.strptime(text, "%H:%M")

        # Return True if the time is valid.
        return True

    # Catch the error if the entered time is invalid.
    except ValueError:

        # Return False so the user can enter another time.
        return False


# This function handles the complete appointment booking process.
# It collects patient preferences, finds appointments and books one.
def book_flow():
    """ask for the patient's preferences, show the best slots and book one."""

    # Load all doctors from the doctors table.
    # Get the specialty of each doctor.
    # Use a set to remove duplicate specialties.
    # Sort the specialties in alphabetical order.
    specialties = sorted({doctor["specialty"] for doctor in load_table("doctors")})

    # Ask the patient which medical specialty they need.
    print("\nWhich specialty do you need?")

    # Display all available specialties.
    # Store the specialty selected by the patient.
    specialty = ask_choice("Specialty number: ", specialties)

    # Ask the patient for their preferred appointment date.
    # The patient can press Enter if any date is acceptable.
    # Use the valid_date function to check the entered date.
    date = ask_optional("Preferred date YYYY-MM-DD (Enter = any): ",
                        valid_date, "Use the format YYYY-MM-DD, e.g. 2026-12-07.")

    # Ask the patient for their preferred time of day.
    # The available choices are morning, afternoon and evening.
    # The patient can press Enter if any time of day is acceptable.
    # The lambda function checks if the answer matches one of the choices.
    time_of_day = ask_optional("Time of day - morning / afternoon / evening (Enter = any): ",
                               lambda t: t.lower() in ("morning", "afternoon", "evening"),
                               "Type morning, afternoon or evening.")

    # Convert the selected time of day into lowercase letters.
    # Keep the value as None if the patient did not select anything.
    time_of_day = time_of_day.lower() if time_of_day else None

    # Ask the patient for a specific preferred appointment time.
    # The patient can press Enter if they have no preferred time.
    # Use the valid_time function to check the entered time.
    preferred_time = ask_optional("Preferred time HH:MM, e.g. 10:00 (Enter = none): ",
                                  valid_time, "Use the format HH:MM, e.g. 09:30.")

    # Run all three algorithms using the patient's preferences.
    # Linear search finds the matching doctors.
    # Filtering finds the suitable appointments.
    # Ranking and merge sort arrange the appointments by score.
    ranked = find_best_appointments(specialty, date, time_of_day, preferred_time)

    # Check if the ranked list is empty.
    if not ranked:

        # Inform the patient if no suitable appointments were found.
        print("\nNo available appointments match your request. Try another date or time.")

        # Stop the booking process and return to the main menu.
        return

    # Select the first 10 appointments from the ranked list.
    # These appointments have the highest scores.
    # If fewer than 10 appointments are available, select all of them.
    top = ranked[:RESULTS_TO_SHOW]

    # Display the number of recommended appointments.
    print(f"\nBest {len(top)} appointments:")

    # Display the column names for the recommended appointments table.
    # The numbers control how much space each column uses.
    # The less than symbol aligns the information to the left.
    print(f"  {'#':<3}{'Doctor':<22}{'Date':<12}{'Time':<14}{'T':<3}{'E':<6}{'D':<6}Score")

    # Go through each recommended appointment.
    # Assign an appointment number starting from 1.
    for number, option in enumerate(top, 1):

        # Get the appointment slot information.
        slot = option["slot"]

        # Display the appointment number and doctor name.
        # Display the appointment date, start time and end time.
        # T represents how close the appointment is to the preferred time.
        # E represents how early the appointment is.
        # D represents the distance score of the clinic.
        # Score represents the final calculated appointment score.
        print(f"  {number:<3}{option['doctor']['name']:<22}{slot['appointment_date']:<12}"
              f"{slot['start_time'] + '-' + slot['end_time']:<14}"
              f"{option['T']:<3}{option['E']:<6}{option['D']:<6}{option['score']}")

    # Ask the patient to select an appointment number.
    # The patient can press Enter to cancel the booking process.
    choice = input("\nEnter a number to book it (Enter = cancel): ").strip()

    # Check if the entered choice is a valid number.
    # Also check if the number is within the recommended appointments.
    if not (choice.isdigit() and 1 <= int(choice) <= len(top)):

        # Inform the patient that no appointment was booked.
        print("No appointment booked.")

        # Stop the booking process and return to the main menu.
        return

    # Ask the patient to enter their name.
    name = input("Patient name: ")

    # Get the appointment selected by the patient.
    # Subtract 1 because Python list positions start at 0.
    chosen = top[int(choice) - 1]

    # Send the selected appointment slot ID and patient name
    # to the database booking function.
    # The database function is responsible for preventing double booking.
    # Check if the appointment could not be booked.
    if not db.book_appointment(chosen["slot"]["slot_id"], name):

        # Display an error message if the booking was unsuccessful.
        # Another patient may have already booked the appointment.
        # The booking may also fail if the patient entered an empty name.
        print("Sorry, that appointment could not be booked "
              "(it may have just been taken, or the name was empty).")


# This function displays appointments that are currently booked.
# It does not display appointments that have been cancelled.
def show_booked_appointments():
    """show only the appointments that are still booked."""

    # Open a connection to the healthcare database.
    conn = db.connect_db()

    # Cancelled appointments remain in the database as appointment history.
    # Only select appointments that currently have the Booked status.

    # The SELECT statement chooses the information to display.
    # This includes the appointment ID, patient name, doctor name,
    # doctor specialty, appointment date and appointment start time.

    # The FROM statement starts with the appointments table.

    # The first JOIN connects the appointments table with the
    # appointment_slots table using the slot ID.

    # The second JOIN connects the appointment_slots table with
    # the doctors table using the doctor ID.

    # The WHERE statement keeps only appointments with Booked status.

    # The ORDER BY statement sorts appointments by date and start time.
    # Earlier appointments are displayed before later appointments.

    # The fetchall function gets all rows that match the SQL query.
    rows = conn.execute("""
        SELECT appointments.appointment_id, appointments.patient_name,
               doctors.name, doctors.specialty,
               appointment_slots.appointment_date, appointment_slots.start_time
        FROM appointments
        JOIN appointment_slots ON appointments.slot_id = appointment_slots.slot_id
        JOIN doctors ON appointment_slots.doctor_id = doctors.doctor_id
        WHERE appointments.status = 'Booked'
        ORDER BY appointment_slots.appointment_date, appointment_slots.start_time
    """).fetchall()

    # Close the database connection after getting the appointments.
    conn.close()

    # Check if there are any booked appointments.
    if not rows:

        # Inform the user if there are no booked appointments.
        print("\nThere are no booked appointments.")

        # Return an empty list because there are no appointments.
        return []

    # Display the heading for the booked appointments table.
    print("\nBooked appointments:")

    # Display the column names for the booked appointments.
    # ID represents the appointment ID.
    # Patient represents the patient's name.
    # Doctor represents the doctor's name.
    # Specialty represents the doctor's medical specialty.
    # Date and Time represent when the appointment starts.
    # The numbers control the width of each column.
    print(f"  {'ID':<5}{'Patient':<20}{'Doctor':<22}{'Specialty':<18}{'Date':<12}Time")

    # Go through every booked appointment returned by the database.
    for row in rows:

        # Display the information stored in each row.
        # row[0] contains the appointment ID.
        # row[1] contains the patient name.
        # row[2] contains the doctor name.
        # row[3] contains the doctor's specialty.
        # row[4] contains the appointment date.
        # row[5] contains the appointment start time.
        print(f"  {row[0]:<5}{row[1]:<20}{row[2]:<22}{row[3]:<18}{row[4]:<12}{row[5]}")

    # Return the list of currently booked appointments.
    # This list can also be used by the cancellation function.
    return rows


# This function handles the appointment cancellation process.
def cancel_flow():
    """show the booked appointments and cancel the one the user picks."""

    # Display all currently booked appointments.
    # Store the returned appointments in the appointments variable.
    appointments = show_booked_appointments()

    # Check if there are any booked appointments to cancel.
    if not appointments:

        # Return to the main menu if there are no booked appointments.
        return

    # Ask the user to enter the ID of the appointment they want to cancel.
    # The user can press Enter to return to the main menu.
    # Remove extra spaces from the entered answer.
    answer = input("Appointment id to cancel (Enter = go back): ").strip()

    # Check if the entered appointment ID contains only numbers.
    if answer.isdigit():

        # Convert the entered appointment ID into an integer.
        # Send the appointment ID to the database cancellation function.

        # The database function changes the appointment status to Cancelled.
        # It also makes the appointment slot available again.
        # Another patient can then book that appointment slot.

        # Check if the appointment cancellation was unsuccessful.
        if not db.cancel_appointment(int(answer)):

            # Display an error message if the appointment ID does not exist
            # or if the appointment has already been cancelled.
            print("That appointment id does not exist or is already cancelled.")


# This is the main function of the appointment scheduling program.
# It prepares the database and displays the main menu.
def main():

    # Create the healthcare database and its required tables.
    db.create_database()

    # Insert doctor information into the doctors table.
    db.insert_doctors()

    # Generate available appointment slots for the next 14 days.
    db.generate_appointment_slots(days=14)

    # Display the name of the program.
    print("Smart Healthcare Appointment Scheduler")

    # Keep displaying the main menu until the user chooses to exit.
    while True:

        # Display the main menu heading.
        print("\nMenu")

        # Display the option to find and book an appointment.
        print("  1. Find and book an appointment")

        # Display the option to view currently booked appointments.
        print("  2. View booked appointments")

        # Display the option to cancel an appointment.
        print("  3. Cancel an appointment")

        # Display the option to exit the program.
        print("  4. Exit")

        # Ask the user to select a menu option from 1 to 4.
        # Remove extra spaces from the entered answer.
        choice = input("Choose 1-4: ").strip()

        # Check if the user selected option 1.
        if choice == "1":

            # Call the booking function to find and book an appointment.
            book_flow()

        # Check if the user selected option 2.
        elif choice == "2":

            # Display only appointments that are currently booked.
            # Cancelled appointments will not be displayed.
            show_booked_appointments()

        # Check if the user selected option 3.
        elif choice == "3":

            # Call the cancellation function.
            # Allow the user to select an appointment to cancel.
            cancel_flow()

        # Check if the user selected option 4.
        elif choice == "4":

            # Display a goodbye message before closing the program.
            print("Goodbye!")

            # Stop the while loop and exit the program.
            break

        # Run this part if the user enters an invalid menu option.
        else:

            # Display an error message asking for a valid option.
            print("Please choose 1, 2, 3 or 4.")


# Check if this Python file is being run directly.
# If the file is being run directly, start the main function.
# If the file is imported into another Python file,
# the main function will not start automatically.
if __name__ == "__main__":

    # Start the Smart Healthcare Appointment Scheduler.
    main()