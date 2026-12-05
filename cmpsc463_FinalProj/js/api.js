// shared functions for communicating with the flask backend

function formatTimeRange(startTime, endTime) {
    function formatClock(time) {
        const [hourText, minute] = time.split(":");
        const hour = Number(hourText);
        return {
            time: `${hour % 12 || 12}:${minute}`,
            period: hour >= 12 ? "PM" : "AM"
        };
    }

    const start = formatClock(startTime);
    const end = formatClock(endTime);
    return start.period === end.period
        ? `${start.time}-${end.time} ${end.period}`
        : `${start.time} ${start.period}-${end.time} ${end.period}`;
}

async function apiRequest(url, options = {}) {
    const response = await fetch(url, {
        headers: {
            "Content-Type": "application/json",
            ...(options.headers || {})
        },
        ...options
    });

    const data = await response.json().catch(() => ({}));

    if (!response.ok) {
        throw new Error(data.error || "Something went wrong. Please try again.");
    }

    return data;
}

const HealthcareAPI = {
    getDoctors() {
        return apiRequest("/api/doctors");
    },

    getSpecialties() {
        return apiRequest("/api/specialties");
    },

    getDoctorSlots(doctorId) {
        return apiRequest(`/api/doctors/${encodeURIComponent(doctorId)}/slots`);
    },

    getRecommendations(preferences) {
        const params = new URLSearchParams();

        Object.entries(preferences).forEach(([key, value]) => {
            if (value) params.set(key, value);
        });

        return apiRequest(`/api/recommendations?${params.toString()}`);
    },

    bookAppointment(slotId, patientName) {
        return apiRequest("/api/book", {
            method: "POST",
            body: JSON.stringify({
                slot_id: Number(slotId),
                patient_name: patientName
            })
        });
    },

    getAppointments() {
        return apiRequest("/api/appointments");
    },

    cancelAppointment(appointmentId) {
        return apiRequest(`/api/cancel/${encodeURIComponent(appointmentId)}`, {
            method: "POST",
            body: JSON.stringify({})
        });
    }
};
