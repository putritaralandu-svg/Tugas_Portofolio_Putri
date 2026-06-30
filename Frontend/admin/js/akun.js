// Script untuk halaman akun admin
document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("akun-form");

  form.addEventListener("submit", e => {
    e.preventDefault();
    const data = {
      username: form.username.value,
      password: form.password.value
    };

    fetch("/api/akun", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify(data)
    })
    .then(res => res.json())
    .then(result => alert(result.message));
  });
});
