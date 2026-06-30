// Script dasar untuk navigasi sidebar admin
document.addEventListener("DOMContentLoaded", () => {
  const links = document.querySelectorAll(".sidebar a");

  links.forEach(link => {
    link.addEventListener("click", e => {
      e.preventDefault();
      const target = e.target.getAttribute("href");
      window.location.href = target;
    });
  });
});
