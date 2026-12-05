document.addEventListener("DOMContentLoaded", async function () {
    const doctorList = document.getElementById("doctorList");
    if (!doctorList) return;

    const searchInput = document.getElementById("doctorSearch");
    const filterSelect = document.getElementById("specialtyFilter");
    const noDoctors = document.getElementById("noDoctors");

    doctorList.innerHTML = "<p>Loading doctors...</p>";

    try {
        const doctors = await HealthcareAPI.getDoctors();
        const specialties = await HealthcareAPI.getSpecialties();

        // Build the specialty filter from the database specialties.
        filterSelect.innerHTML = '<option value="">All Specialties</option>';
        specialties.forEach(function (specialty) {
            const option = document.createElement("option");
            option.value = specialty;
            option.textContent = specialty;
            filterSelect.appendChild(option);
        });

        function displayDoctors() {
            const searchValue = searchInput.value.trim().toLowerCase();
            const selectedSpecialty = filterSelect.value;

            const filteredDoctors = doctors.filter(function (doctor) {
                const matchesName = doctor.name.toLowerCase().includes(searchValue);
                const matchesSpecialty =
                    !selectedSpecialty || doctor.specialty === selectedSpecialty;
                return matchesName && matchesSpecialty;
            });

            doctorList.innerHTML = "";
            noDoctors.hidden = filteredDoctors.length !== 0;

            filteredDoctors.forEach(function (doctor) {
                const card = document.createElement("div");
                card.className = "doctor-card";

                const heading = document.createElement("h3");
                heading.textContent = doctor.name;

                const specialty = document.createElement("p");
                specialty.textContent = doctor.specialty;

                const button = document.createElement("a");
                button.textContent = "Book Appointment";
                button.href = `booking.html?doctor=${doctor.doctor_id}`;
                button.className = "doctor-book-btn";

                card.append(heading, specialty, button);
                doctorList.appendChild(card);
            });
        }

        searchInput.addEventListener("input", displayDoctors);
        filterSelect.addEventListener("change", displayDoctors);
        displayDoctors();
    } catch (error) {
        doctorList.innerHTML = "";
        noDoctors.hidden = false;
        noDoctors.textContent = error.message;
    }
});
