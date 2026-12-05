document.addEventListener("DOMContentLoaded", function () {
    const recommendationList = document.getElementById("recommendationList");
    if (!recommendationList) return;

    const form = document.getElementById("recommendationForm");
    const specialtyInput = document.getElementById("recommendationSpecialty");
    const dateInput = document.getElementById("recommendationDate");
    const timeOfDayInput = document.getElementById("recommendationTimeOfDay");
    const preferredTimeInput = document.getElementById("preferredTime");
    const selectedSpecialty = document.getElementById("selectedSpecialty");
    const selectedTime = document.getElementById("selectedTime");

    function formatDate(date) {
        return new Date(date + "T12:00:00").toLocaleDateString("en-US", {
            year: "numeric",
            month: "long",
            day: "numeric"
        });
    }

    async function loadSpecialties() {
        const specialties = await HealthcareAPI.getSpecialties();
        specialtyInput.innerHTML = '<option value="">Select a specialty</option>';

        specialties.forEach(function (specialty) {
            const option = document.createElement("option");
            option.value = specialty;
            option.textContent = specialty;
            specialtyInput.appendChild(option);
        });

        const params = new URLSearchParams(window.location.search);
        const initialSpecialty = params.get("specialty");
        if (initialSpecialty && specialties.includes(initialSpecialty)) {
            specialtyInput.value = initialSpecialty;
        } else if (specialties.includes("Cardiology")) {
            specialtyInput.value = "Cardiology";
        }
    }

    async function loadRecommendations(event) {
        if (event) event.preventDefault();

        const specialty = specialtyInput.value;
        if (!specialty) {
            alert("Please select a specialty.");
            return;
        }

        selectedSpecialty.textContent = specialty;
        selectedTime.textContent = timeOfDayInput.value || "Any time";
        recommendationList.innerHTML = "<p>Finding the best available appointments...</p>";

        try {
            const results = await HealthcareAPI.getRecommendations({
                specialty: specialty,
                date: dateInput.value,
                time_of_day: timeOfDayInput.value,
                preferred_time: preferredTimeInput.value
            });

            recommendationList.innerHTML = "";

            if (results.length === 0) {
                recommendationList.innerHTML = "<p>No appointments match those preferences. Try another date or time.</p>";
                return;
            }

            // Show the ten highest-priority results, rather than flooding the page.
            results.slice(0, 10).forEach(function (appointment, index) {
                const card = document.createElement("div");
                card.className = "recommendation-card";

                const badge = document.createElement("span");
                badge.className = "match-label";
                badge.textContent = index === 0 ? "Best Match" : `Recommendation ${index + 1}`;

                const heading = document.createElement("h3");
                heading.textContent = appointment.doctor;

                const specialtyText = document.createElement("p");
                specialtyText.textContent = appointment.specialty;

                const date = document.createElement("p");
                date.className = "appointment-detail";
                date.textContent = "Date: " + formatDate(appointment.date);

                const time = document.createElement("p");
                time.className = "appointment-detail";
                time.textContent = "Time: " + formatTimeRange(appointment.time, appointment.end_time);

                const score = document.createElement("p");
                score.className = "appointment-detail";
                score.textContent = "Match score: " + appointment.score;

                const button = document.createElement("a");
                button.className = "recommendation-btn";
                button.textContent = "Book This Appointment";
                button.href =
                    `booking.html?doctor=${appointment.doctor_id}` +
                    `&date=${encodeURIComponent(appointment.date)}` +
                    `&slot=${appointment.slot_id}`;

                card.append(badge, heading, specialtyText, date, time, score, button);
                recommendationList.appendChild(card);
            });
        } catch (error) {
            recommendationList.innerHTML = "";
            const message = document.createElement("p");
            message.textContent = error.message;
            recommendationList.appendChild(message);
        }
    }

    form.addEventListener("submit", loadRecommendations);

    loadSpecialties()
        .then(() => loadRecommendations())
        .catch(error => {
            recommendationList.textContent = error.message;
        });
});
