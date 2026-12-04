const bookingForm = document.getElementById("bookingForm");
const dateInput = document.getElementById("date");
const today = new Date().toISOString().split("T")[0];

dateInput.min = today;

bookingForm.addEventListener("submit", function(event) {

    event.preventDefault();

    const patientName =
        document.getElementById("fullName").value;

    alert(
        "Thank you, " + patientName +
        "! Your appointment request has been received."
    );

    bookingForm.reset();

});