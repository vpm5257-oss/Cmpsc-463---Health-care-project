document.addEventListener("DOMContentLoaded", function () {
    const upcomingList = document.getElementById("upcomingAppointmentsList");
    const historyList = document.getElementById("appointmentHistoryList");
    const appointmentsList = document.getElementById("appointmentsList");
    if (!upcomingList && !historyList && !appointmentsList) return;

    function formatDate(date) {
        return new Date(`${date}T12:00:00`).toLocaleDateString("en-US", {
            year: "numeric",
            month: "long",
            day: "numeric"
        });
    }

    function displayStatus(appointment) {
        if (appointment.status === "Cancelled") return "Cancelled";
        const [year, month, day] = appointment.date.split("-").map(Number);
        const [hour, minute] = appointment.time.split(":").map(Number);
        return new Date(year, month - 1, day, hour, minute) < new Date()
            ? "Completed"
            : "Upcoming";
    }

    function createAppointmentCard(appointment, status, onCancel) {
        const card = document.createElement("article");
        card.className = "appointment-card home-appointment-card";

        const info = document.createElement("div");
        info.className = "appointment-info";

        const heading = document.createElement("h3");
        heading.textContent = appointment.doctor;

        const details = [
            ["Patient", appointment.patient_name],
            ["Specialty", appointment.specialty],
            ["Date", formatDate(appointment.date)],
            ["Time", formatTimeRange(appointment.time, appointment.end_time)]
        ];
        info.appendChild(heading);
        details.forEach(([label, value]) => {
            const line = document.createElement("p");
            const strong = document.createElement("strong");
            strong.textContent = `${label}: `;
            line.append(strong, document.createTextNode(value));
            info.appendChild(line);
        });

        const badge = document.createElement("span");
        badge.className = `appointment-status status-${status.toLowerCase()}`;
        badge.textContent = status;
        info.appendChild(badge);
        card.appendChild(info);

        if (status === "Upcoming" && appointment.status === "Booked" && onCancel) {
            const cancelButton = document.createElement("button");
            cancelButton.className = "cancel-button";
            cancelButton.textContent = "Cancel Appointment";
            cancelButton.addEventListener("click", () => onCancel(appointment, cancelButton));
            card.appendChild(cancelButton);
        }
        return card;
    }

    function setMessage(list, message) {
        if (!list) return;
        const paragraph = document.createElement("p");
        paragraph.className = "empty-message";
        paragraph.textContent = message;
        list.replaceChildren(paragraph);
    }

    async function displayAppointments() {
        [upcomingList, historyList, appointmentsList].filter(Boolean)
            .forEach(list => setMessage(list, "Loading appointments..."));

        try {
            const appointments = await HealthcareAPI.getAppointments();
            const rows = appointments.map(appointment => ({
                ...appointment,
                displayStatus: displayStatus(appointment)
            }));
            const upcoming = rows
                .filter(appointment => appointment.displayStatus === "Upcoming")
                .sort((a, b) => `${a.date} ${a.time}`.localeCompare(`${b.date} ${b.time}`));
            const history = rows
                .filter(appointment => appointment.displayStatus !== "Upcoming")
                .sort((a, b) => `${b.date} ${b.time}`.localeCompare(`${a.date} ${a.time}`));

            if (upcomingList) {
                upcomingList.replaceChildren();
                if (upcoming.length) {
                    upcoming.forEach(appointment => upcomingList.appendChild(
                        createAppointmentCard(appointment, appointment.displayStatus, cancelAppointment)
                    ));
                } else {
                    setMessage(upcomingList, "You have no upcoming appointments.");
                }
            }

            if (historyList) {
                historyList.replaceChildren();
                if (history.length) {
                    history.forEach(appointment => historyList.appendChild(
                        createAppointmentCard(appointment, appointment.displayStatus)
                    ));
                } else {
                    setMessage(historyList, "Your appointment history will appear here.");
                }
            }

            if (appointmentsList) {
                appointmentsList.replaceChildren();
                if (rows.length) {
                    rows.forEach(appointment => appointmentsList.appendChild(
                        createAppointmentCard(appointment, appointment.displayStatus, cancelAppointment)
                    ));
                } else {
                    setMessage(appointmentsList, "No appointments have been booked yet.");
                }
            }

            const count = (status) => rows.filter(row => row.displayStatus === status).length;
            ["upcomingCount", "completedCount", "cancelledCount"].forEach((id, index) => {
                const element = document.getElementById(id);
                if (element) element.textContent = count(["Upcoming", "Completed", "Cancelled"][index]);
            });
        } catch (error) {
            [upcomingList, historyList, appointmentsList].filter(Boolean)
                .forEach(list => setMessage(list, error.message));
        }
    }

    async function cancelAppointment(appointment, button) {
        if (!confirm("Are you sure you want to cancel this appointment?")) return;
        button.disabled = true;
        try {
            await HealthcareAPI.cancelAppointment(appointment.appointment_id);
            await displayAppointments();
        } catch (error) {
            alert(error.message);
            button.disabled = false;
        }
    }

    displayAppointments();

    const availableDoctorsCount = document.getElementById("availableDoctorsCount");
    if (availableDoctorsCount) {
        HealthcareAPI.getDoctors()
            .then(doctors => { availableDoctorsCount.textContent = doctors.length; })
            .catch(() => { availableDoctorsCount.textContent = "—"; });
    }
});
