document.addEventListener("DOMContentLoaded", async function () {
    const bookingForm = document.getElementById("bookingForm");
    if (!bookingForm) return;

    const specialtySelect = document.getElementById("specialty");
    const doctorSelect = document.getElementById("doctor");
    const dateInput = document.getElementById("date");
    const timeSelect = document.getElementById("time");
    const submitButton = bookingForm.querySelector('button[type="submit"]');

    const today = new Date();
    const localToday = [
        today.getFullYear(),
        String(today.getMonth() + 1).padStart(2, "0"),
        String(today.getDate()).padStart(2, "0")
    ].join("-");
    dateInput.min = localToday;

    let doctors = [];
    let availableSlots = [];

    function resetOptions(select, placeholder) {
        select.innerHTML = "";
        const option = document.createElement("option");
        option.value = "";
        option.textContent = placeholder;
        select.appendChild(option);
    }

    async function loadSlots() {
        resetOptions(timeSelect, "Select a time");
        availableSlots = [];

        if (!doctorSelect.value || !dateInput.value) return;

        try {
            const slots = await HealthcareAPI.getDoctorSlots(doctorSelect.value);
            availableSlots = slots.filter(slot => slot.appointment_date === dateInput.value);

            availableSlots.forEach(function (slot) {
                const option = document.createElement("option");
                option.value = slot.slot_id;
                option.textContent = formatTimeRange(slot.start_time, slot.end_time);
                timeSelect.appendChild(option);
            });

            if (availableSlots.length === 0) {
                resetOptions(timeSelect, "No available times for this date");
            }
        } catch (error) {
            alert(error.message);
        }
    }

    try {
        [doctors] = await Promise.all([HealthcareAPI.getDoctors()]);

        const specialties = await HealthcareAPI.getSpecialties();
        resetOptions(specialtySelect, "Select a specialty");
        specialties.forEach(function (specialty) {
            const option = document.createElement("option");
            option.value = specialty;
            option.textContent = specialty;
            specialtySelect.appendChild(option);
        });

        resetOptions(doctorSelect, "Select a doctor");
        resetOptions(timeSelect, "Select a time");

        specialtySelect.addEventListener("change", function () {
            resetOptions(doctorSelect, "Select a doctor");
            resetOptions(timeSelect, "Select a time");
            dateInput.value = "";
            availableSlots = [];

            doctors
                .filter(doctor => doctor.specialty === specialtySelect.value)
                .forEach(function (doctor) {
                    const option = document.createElement("option");
                    option.value = doctor.doctor_id;
                    option.textContent = doctor.name;
                    doctorSelect.appendChild(option);
                });
        });

        doctorSelect.addEventListener("change", loadSlots);
        dateInput.addEventListener("change", loadSlots);

        // Support links from the doctor list and recommendations page.
        const params = new URLSearchParams(window.location.search);
        const requestedDoctor = params.get("doctor");
        const requestedDate = params.get("date");
        const requestedSlot = params.get("slot");

        if (requestedDoctor) {
            const doctor = doctors.find(d => String(d.doctor_id) === requestedDoctor);
            if (doctor) {
                specialtySelect.value = doctor.specialty;
                specialtySelect.dispatchEvent(new Event("change"));
                doctorSelect.value = String(doctor.doctor_id);
            }
        }

        if (requestedDate) dateInput.value = requestedDate;
        if (requestedDoctor && requestedDate) {
            await loadSlots();
            if (requestedSlot) timeSelect.value = requestedSlot;
        }
    } catch (error) {
        alert("Could not load booking information: " + error.message);
        submitButton.disabled = true;
    }

    bookingForm.addEventListener("submit", async function (event) {
        event.preventDefault();

        const patientName = document.getElementById("fullName").value.trim();
        const slotId = timeSelect.value;

        if (!patientName || !slotId) {
            alert("Please enter your name and select an available appointment time.");
            return;
        }

        submitButton.disabled = true;
        submitButton.textContent = "Booking...";

        try {
            const result = await HealthcareAPI.bookAppointment(slotId, patientName);
            alert(result.message || "Appointment booked successfully.");
            bookingForm.reset();
            resetOptions(doctorSelect, "Select a doctor");
            resetOptions(timeSelect, "Select a time");
            availableSlots = [];
            window.location.href = "index.html#upcoming-appointments";
        } catch (error) {
            alert(error.message);
            await loadSlots();
        } finally {
            submitButton.disabled = false;
            submitButton.textContent = "Submit Appointment Request";
        }
    });
});
