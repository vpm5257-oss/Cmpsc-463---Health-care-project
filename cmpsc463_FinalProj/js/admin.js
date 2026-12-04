
// SAMPLE APPOINTMENT DATA

const adminAppointments = [
    {
        patient: "John Anderson",
        doctor: "Dr. Sarah Johnson",
        specialty: "Cardiology",
        date: "2026-12-08",
        status: "Upcoming"
    },
    {
        patient: "Emma Wilson",
        doctor: "Dr. Emily Brown",
        specialty: "Dermatology",
        date: "2026-11-20",
        status: "Completed"
    },
    {
        patient: "David Miller",
        doctor: "Dr. Michael Smith",
        specialty: "Cardiology",
        date: "2026-12-12",
        status: "Upcoming"
    },
    {
        patient: "Sophia Davis",
        doctor: "Dr. James Wilson",
        specialty: "Dermatology",
        date: "2026-11-15",
        status: "Cancelled"
    },
    {
        patient: "Liam Taylor",
        doctor: "Dr. Sarah Johnson",
        specialty: "Cardiology",
        date: "2026-11-10",
        status: "Completed"
    }
];


// FORMAT DATE

function formatAdminDate(date) {
    return new Date(date + "T12:00:00").toLocaleDateString("en-US", {
        year: "numeric",
        month: "long",
        day: "numeric"
    });
}


// DISPLAY APPOINTMENTS

function displayAdminAppointments() {
    const tableBody = document.getElementById("adminAppointments");

    tableBody.innerHTML = "";

    adminAppointments.forEach(function (appointment) {
        const row = document.createElement("tr");

        const statusClass = appointment.status.toLowerCase();

        row.innerHTML = `
            <td>${appointment.patient}</td>
            <td>${appointment.doctor}</td>
            <td>${appointment.specialty}</td>
            <td>${formatAdminDate(appointment.date)}</td>
            <td>
                <span class="admin-status ${statusClass}">
                    ${appointment.status}
                </span>
            </td>
        `;

        tableBody.appendChild(row);
    });
}


// DISPLAY DOCTORS FROM DOCTORS.JS

function displayAdminDoctors() {
    const doctorsContainer = document.getElementById("adminDoctors");

    doctorsContainer.innerHTML = "";

    doctors.forEach(function (doctor) {
        const card = document.createElement("div");

        card.className = "admin-doctor-card";

        card.innerHTML = `
            <h3>${doctor.name}</h3>
            <p>${doctor.specialty}</p>
            <span class="doctor-active">● Listed in system</span>
        `;

        doctorsContainer.appendChild(card);
    });
}


// UPDATE DASHBOARD STATISTICS

function updateAdminStats() {

    document.getElementById("totalAppointments").textContent =
        adminAppointments.length;

    document.getElementById("pendingAppointments").textContent =
        adminAppointments.filter(function (a) {
            return a.status === "Upcoming";
        }).length;

    document.getElementById("totalDoctors").textContent =
        doctors.length;

    const uniquePatients = new Set(
        adminAppointments.map(function (a) {
            return a.patient;
        })
    );

    document.getElementById("totalPatients").textContent =
        uniquePatients.size;
}


// LOAD ADMIN DASHBOARD

displayAdminAppointments();
displayAdminDoctors();
updateAdminStats();