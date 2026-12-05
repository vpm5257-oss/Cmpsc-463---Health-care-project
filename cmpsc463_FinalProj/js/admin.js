document.addEventListener("DOMContentLoaded", async function () {
    const tableBody = document.getElementById("adminAppointments");
    const doctorsContainer = document.getElementById("adminDoctors");

    function formatDate(date) {
        return new Date(date + "T12:00:00").toLocaleDateString("en-US", {
            year: "numeric", month: "long", day: "numeric"
        });
    }

    try {
        const [appointments, doctors] = await Promise.all([
            HealthcareAPI.getAppointments(),
            HealthcareAPI.getDoctors()
        ]);

        tableBody.innerHTML = "";
        appointments.slice(-10).reverse().forEach(function (appointment) {
            const row = document.createElement("tr");
            [
                appointment.patient_name,
                appointment.doctor,
                appointment.specialty,
                formatDate(appointment.date),
                appointment.status
            ].forEach(function (value) {
                const cell = document.createElement("td");
                cell.textContent = value;
                row.appendChild(cell);
            });
            tableBody.appendChild(row);
        });

        doctorsContainer.innerHTML = "";
        doctors.forEach(function (doctor) {
            const card = document.createElement("div");
            card.className = "admin-doctor-card";
            const name = document.createElement("h3");
            name.textContent = doctor.name;
            const specialty = document.createElement("p");
            specialty.textContent = doctor.specialty;
            const active = document.createElement("span");
            active.className = "doctor-active";
            active.textContent = "● Listed in system";
            card.append(name, specialty, active);
            doctorsContainer.appendChild(card);
        });

        document.getElementById("totalAppointments").textContent = appointments.length;
        document.getElementById("pendingAppointments").textContent =
            appointments.filter(a => a.status === "Booked").length;
        document.getElementById("totalDoctors").textContent = doctors.length;
        document.getElementById("totalPatients").textContent =
            new Set(appointments.map(a => a.patient_name)).size;
    } catch (error) {
        tableBody.innerHTML = `<tr><td colspan="5">${error.message}</td></tr>`;
        doctorsContainer.textContent = error.message;
    }
});
