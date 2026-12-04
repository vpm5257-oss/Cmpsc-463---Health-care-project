// TEMPORARY DOCTOR DATABASE

const doctors = [
    {
        id: 1,
        name: "Dr. Sarah Johnson",
        specialty: "Cardiology"
    },
    {
        id: 2,
        name: "Dr. Michael Smith",
        specialty: "Cardiology"
    },
    {
        id: 3,
        name: "Dr. Emily Brown",
        specialty: "Dermatology"
    },
    {
        id: 4,
        name: "Dr. James Wilson",
        specialty: "Dermatology"
    },
    {
        id: 5,
        name: "Dr. David Lee",
        specialty: "Neurology"
    },
    {
        id: 6,
        name: "Dr. Olivia Davis",
        specialty: "Pediatrics"
    },
    {
        id: 7,
        name: "Dr. Daniel White",
        specialty: "General Medicine"
    }
];


// PAGE FUNCTIONALITY

document.addEventListener("DOMContentLoaded", function () {

    // BOOKING PAGE FUNCTIONALITY

    const specialtySelect =
        document.getElementById("specialty");

    const doctorSelect =
        document.getElementById("doctor");

    if (specialtySelect && doctorSelect) {

        specialtySelect.addEventListener("change", function () {

            const selectedSpecialty = specialtySelect.value;

            doctorSelect.innerHTML =
                '<option value="">Select a doctor</option>';

            const filteredDoctors = doctors.filter(function (doctor) {
                return doctor.specialty === selectedSpecialty;
            });

            filteredDoctors.forEach(function (doctor) {

                const option = document.createElement("option");

                option.value = doctor.id;
                option.textContent = doctor.name;

                doctorSelect.appendChild(option);

            });

        });
        // PRESELECT DOCTOR FROM URL

const params = new URLSearchParams(window.location.search);

const requestedDoctorId = params.get("doctor");

if (requestedDoctorId) {

    const selectedDoctor = doctors.find(function (doctor) {
        return doctor.id === Number(requestedDoctorId);
    });

    if (selectedDoctor) {

        specialtySelect.value = selectedDoctor.specialty;

        specialtySelect.dispatchEvent(
            new Event("change")
        );

        doctorSelect.value = String(selectedDoctor.id);

    }
}
    }
    // DOCTOR LISTING PAGE FUNCTIONALITY

    const doctorList =
        document.getElementById("doctorList");

    if (doctorList) {

        const searchInput =
            document.getElementById("doctorSearch");

        const filterSelect =
            document.getElementById("specialtyFilter");

        const noDoctors =
            document.getElementById("noDoctors");


        function displayDoctors() {

            const searchValue =
                searchInput.value.toLowerCase();

            const selectedSpecialty =
                filterSelect.value;

            const filteredDoctors = doctors.filter(function (doctor) {

                const matchesName =
                    doctor.name.toLowerCase().includes(searchValue);

                const matchesSpecialty =
                    selectedSpecialty === "" ||
                    doctor.specialty === selectedSpecialty;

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
                button.href =
                    "booking.html?doctor=" + doctor.id;

                button.className = "doctor-book-btn";

                card.appendChild(heading);
                card.appendChild(specialty);
                card.appendChild(button);

                doctorList.appendChild(card);

            });

        }


        searchInput.addEventListener("input", displayDoctors);

        filterSelect.addEventListener("change", displayDoctors);

        displayDoctors();

    }

});