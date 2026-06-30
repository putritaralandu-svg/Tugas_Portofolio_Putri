// Script untuk menampilkan daftar proyek di halaman profil
document.addEventListener("DOMContentLoaded", () => {
  fetch("/api/projects")
    .then(res => res.json())
    .then(data => {
      const container = document.getElementById("projects-container");
      container.innerHTML = data.map(p => `
        <div class="project-card">
          <img src="${p.image_url}" alt="${p.title}">
          <h4>${p.title}</h4>
          <p>${p.description}</p>
          <a href="${p.link}" target="_blank">Lihat Proyek</a>
        </div>
      `).join("");
    });
});
