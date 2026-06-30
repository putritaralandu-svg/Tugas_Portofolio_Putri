// Script CRUD skills
document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("skills-form");
  const list = document.getElementById("skills-list");

  function loadSkills() {
    fetch("/api/skills")
      .then(res => res.json())
      .then(data => {
        list.innerHTML = data.map(s => `
          <li>${s.name} - ${s.level}
            <button onclick="deleteSkill(${s.id})">Hapus</button>
          </li>
        `).join("");
      });
  }

  form.addEventListener("submit", e => {
    e.preventDefault();
    const data = {
      name: form.name.value,
      level: form.level.value
    };

    fetch("/api/skills", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify(data)
    }).then(() => loadSkills());
  });

  window.deleteSkill = id => {
    fetch(`/api/skills/${id}`, {method: "DELETE"})
      .then(() => loadSkills());
  };

  loadSkills();
});

document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("skills-form");
  const list = document.getElementById("skills-list");

  function loadSkills() {
    fetch("/api/skills")
      .then(res => res.json())
      .then(data => {
        list.innerHTML = data.map(s => `<li>${s.name} - ${s.level}</li>`).join("");
      });
  }

  form.addEventListener("submit", e => {
    e.preventDefault();
    const data = {
      name: form.name.value,
      level: form.level.value
    };

    fetch("/api/skills", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify(data)
    }).then(() => loadSkills());
  });

  loadSkills();
});
