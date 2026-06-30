// Script dashboard admin untuk menampilkan ringkasan data
document.addEventListener("DOMContentLoaded", () => {
  Promise.all([
    fetch("/api/profiles").then(res => res.json()),
    fetch("/api/skills").then(res => res.json()),
    fetch("/api/experience").then(res => res.json()),
    fetch("/api/projects").then(res => res.json())
  ]).then(([profiles, skills, experiences, projects]) => {
    document.getElementById("count-profiles").textContent = profiles.length;
    document.getElementById("count-skills").textContent = skills.length;
    document.getElementById("count-experience").textContent = experiences.length;
    document.getElementById("count-projects").textContent = projects.length;
  });
});
