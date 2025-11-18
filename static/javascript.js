document.addEventListener("DOMContentLoaded", function () {
  const form = document.getElementById("loginForm");

  form.addEventListener("submit", function (event) {
    const email = document.getElementById("adminEmail").value.trim();
    const pass = document.getElementById("adminPassword").value.trim();

    if (!email || !pass) {
      alert("Please fill in all fields!");
      event.preventDefault(); // stops the form from submitting
    } else {
      console.log("Logging in...");
    }
  });
});
