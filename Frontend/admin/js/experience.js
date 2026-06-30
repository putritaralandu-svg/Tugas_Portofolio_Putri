// Script CRUD pengalaman
document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("experience-form");
  const container = document.getElementById("experience-list");

  function loadExperience() {
    fetch("/api/experience")
      .then(res => res.json())
      .then(data => {
        container.innerHTML = data.map(e => `
          <div class="exp-card">
            <h4>${e.title} @ ${e.company}</h4>
            <p>${e.start_date} - ${e.end_date}</p>
            <p>${e.description}</p>
            <button onclick="deleteExperience(${e.id})">Hapus</button>
          </div>
        `).join("");
      });
  }

  form.addEventListener("submit", e => {
    e.preventDefault();
    const data = {
      title: form.title.value,
      company: form.company.value,
      start_date: form.start_date.value,
      end_date: form.end_date.value,
      description: form.description.value
    };

    fetch("/api/experience", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify(data)
    }).then(() => loadExperience());
  });

  window.deleteExperience = id => {
    fetch(`/api/experience/${id}`, {method: "DELETE"})
      .then(() => loadExperience());
  };

  loadExperience();
});
