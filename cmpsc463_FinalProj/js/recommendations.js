document.addEventListener("DOMContentLoaded", function () {

    const recommendations = [
        {
            doctorId: 1,
            date: "December 8, 2026",
            time: "10:00 AM",
            match: "Best Match"
        },
        {
            doctorId: 2,
            date: "December 9, 2026",
            time: "1:00 PM",
            match: "Recommended"
        },
        {
            doctorId: 1,
            date: "December 10, 2026",
            time: "9:00 AM",
            match: "Recommended"
        }
    ];

    const recommendationList =
        document.getElementById("recommendationList");

    recommendations.forEach(function (appointment, index) {

        const doctor = doctors.find(function (item) {
            return item.id === appointment.doctorId;
        });

        if (!doctor) return;

        const card = document.createElement("div");

        card.className = "recommendation-card";

        const badge = document.createElement("span");
        badge.className = "match-label";
        badge.textContent = appointment.match;

        const heading = document.createElement("h3");
        heading.textContent = doctor.name;

        const specialty = document.createElement("p");
        specialty.textContent = doctor.specialty;

        const date = document.createElement("p");
        date.className = "appointment-detail";
        date.textContent = "Date: " + appointment.date;

        const time = document.createElement("p");
        time.className = "appointment-detail";
        time.textContent = "Time: " + appointment.time;

        const button = document.createElement("a");
        button.className = "recommendation-btn";
        button.textContent = "Book This Appointment";

        button.href =
            "booking.html?doctor=" + doctor.id;

        card.appendChild(badge);
        card.appendChild(heading);
        card.appendChild(specialty);
        card.appendChild(date);
        card.appendChild(time);
        card.appendChild(button);

        recommendationList.appendChild(card);

    });

});