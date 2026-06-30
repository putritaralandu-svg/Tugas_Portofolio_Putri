// Script untuk inisialisasi data awal admin
document.addEventListener("DOMContentLoaded", () => {
  console.log("Init data admin loaded");

  // Bisa dipakai untuk preload data default
  fetch("/api/init")
    .then(res => res.json())
    .then(data => console.log("Data awal:", data));
});
