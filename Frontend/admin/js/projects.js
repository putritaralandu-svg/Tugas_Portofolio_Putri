// Script CRUD proyek
document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("projects-form");
  const container = document.getElementById("projects-list");

  function loadProjects() {
    fetch("/api/projects")
      .then(res => res.json())
      .then(data => {
        container.innerHTML = data.map(p => `
          <div class="project-card">
            <h4>${p.title}</h4>
            <p>${p.description}</p>
            <a href="${p.link}" target="_blank">Lihat</a>
            <button onclick="deleteProject(${p.id})">Hapus</button>
          </div>
        `).join("");
      });
  }

  form.addEventListener("submit", e => {
    e.preventDefault();
    const data = {
      title: form.title.value,
      description: form.description.value,
      link: form.link.value,
      image_url: form.image_url.value
    };

    fetch("/api/projects", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify(data)
    }).then(() => loadProjects());
  });

  window.deleteProject = id => {
    fetch(`/api/projects/${id}`, {method: "DELETE"})
      .then(() => loadProjects());
  };

  loadProjects();
});
