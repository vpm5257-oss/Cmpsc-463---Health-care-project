// Sample appointment data for demonstration
const appointments = [
    {
        id: 1,
        doctor: "Dr. Sarah Johnson",
        specialty: "Cardiology",
        date: "2026-12-08",
        time: "10:00 AM",
        status: "Upcoming"
    },
    {
        id: 2,
        doctor: "Dr. Emily Brown",
        specialty: "Dermatology",
        date: "2026-11-20",
        time: "2:00 PM",
        status: "Completed"
    },
    {
        id: 3,
        doctor: "Dr. Michael Smith",
        specialty: "Cardiology",
        date: "2026-12-12",
        time: "11:30 AM",
        status: "Upcoming"
    }
];

// Display appointments
function displayAppointments() {
    const appointmentsList = document.getElementById("appointmentsList");

    appointmentsList.innerHTML = "";

    appointments.forEach(appointment => {
        const card = document.createElement("div");
        card.className = "appointment-card";

        const statusClass = appointment.status.toLowerCase();

        card.innerHTML = `
            <div class="appointment-info">
                <h3>${appointment.doctor}</h3>
                <p><strong>Specialty:</strong> ${appointment.specialty}</p>
                <p><strong>Date:</strong> ${new Date(appointment.date + "T12:00:00").toLocaleDateString
                ("en-US", {year: "numeric",month: "long",day: "numeric"})}
                </p>
                <p><strong>Time:</strong> ${appointment.time}</p>
                <span class="appointment-status status-${statusClass}">
                    ${appointment.status}
                </span>
            </div>

            <div>
                ${
                    appointment.status === "Upcoming"
                    ? `<button class="cancel-button"
                        onclick="cancelAppointment(${appointment.id})">
                        Cancel Appointment
                       </button>`
                    : ""
                }
            </div>
        `;

        appointmentsList.appendChild(card);
    });

    updateSummary();
}

// Update appointment counts
function updateSummary() {
    document.getElementById("upcomingCount").textContent =
        appointments.filter(a => a.status === "Upcoming").length;

    document.getElementById("completedCount").textContent =
        appointments.filter(a => a.status === "Completed").length;

    document.getElementById("cancelledCount").textContent =
        appointments.filter(a => a.status === "Cancelled").length;
}

// Cancel an appointment
function cancelAppointment(id) {
    const confirmed = confirm("Are you sure you want to cancel this appointment?");

    if (!confirmed) return;

    const appointment = appointments.find(a => a.id === id);

    if (appointment) {
        appointment.status = "Cancelled";
        displayAppointments();
    }
}

// Load appointments when page opens
displayAppointments();