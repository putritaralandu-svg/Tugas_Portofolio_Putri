// Script login admin
document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("login-form");

  form.addEventListener("submit", e => {
    e.preventDefault();
    const data = {
      username: form.username.value,
      password: form.password.value
    };

    fetch("/api/login", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify(data)
    })
    .then(res => res.json())
    .then(result => {
      if (result.success) {
        window.location.href = "dashboard.html";
      } else {
        alert("Login gagal!");
      }
    });
  });
});
